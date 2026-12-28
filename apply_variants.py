"""Warianty produktów w menu (backend + caffenacci.company).

Uruchom w katalogu głównym repo:
    python apply_variants.py --check   # tylko sprawdza, nic nie zapisuje
    python apply_variants.py
Wszystko albo nic: gdy któryś fragment nie pasuje, żaden plik nie jest zmieniany.
"""
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path.cwd()
B = "backend/app/"
C = "caffenacci.company/src/"
EDITS: list[tuple[str, str, str]] = []


def rep(path, old, new):
    EDITS.append((path, old, new))


def after(path, anchor, extra):
    rep(path, anchor, anchor + extra)


def before(path, anchor, extra):
    rep(path, anchor, extra + anchor)


# ═══ BACKEND ═══════════════════════════════════════════════════════════════

f = B + "models/menu.py"
after(f, '    section = relationship("MenuSection", back_populates="items")', '''
    # Gdy są warianty, `price` = cena najtańszego (liczona przy zapisie menu).
    variants = relationship(
        "MenuItemVariant",
        cascade="all, delete-orphan",
        order_by="MenuItemVariant.position",
        lazy="selectin",
    )


class MenuItemVariant(Base):
    __tablename__ = "menu_item_variants"

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))
    item_id = Column(ID, ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(50), nullable=False)
    price = Column(Money, nullable=False)
    position = Column(Integer, nullable=False, default=0)''')

rep(B + "models/__init__.py",
    "from app.models.menu import MenuSection, MenuItem",
    "from app.models.menu import MenuSection, MenuItem, MenuItemVariant")

f = B + "schemas/menu.py"
before(f, "# ── Items ─", '''MAX_VARIANTS = 6


class MenuVariantIn(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., max_length=50)
    price: float = Field(..., ge=0, allow_inf_nan=False)
    position: int = Field(0, ge=0)

    @field_validator("name")
    @classmethod
    def _name(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Każdy wariant musi mieć nazwę.")
        return v


class MenuVariantOut(BaseModel):
    id: str
    name: str
    price: float
    position: int
    model_config = {"from_attributes": True}


''')
after(f, '''    # Omit availability when the editor has not changed it.
    is_unavailable: Optional[bool] = None
''', '''    # None = bez zmian (starszy klient nie skasuje wariantów); [] = usuń wszystkie.
    variants: Optional[List[MenuVariantIn]] = None

    @field_validator("variants")
    @classmethod
    def validate_variants(cls, v):
        if v is None:
            return None
        if len(v) > MAX_VARIANTS:
            raise ValueError(f"Produkt może mieć maksymalnie {MAX_VARIANTS} wariantów.")
        if len({x.name.casefold() for x in v}) != len(v):
            raise ValueError("Nazwy wariantów w produkcie muszą być różne.")
        return sorted(v, key=lambda x: x.position)
''')
after(f, '''class MenuItemOut(MenuItemBase):
    id: str
''', '''    variants: List[MenuVariantOut] = []
''')

f = B + "routers/menu.py"
rep(f, "from app.models.menu import MenuSection, MenuItem\n",
       "from app.models.menu import MenuSection, MenuItem, MenuItemVariant\n")
after(f, '''        raise HTTPException(404, detail="Menu section or item does not exist.")
''', '''    for sec_data in payload.sections:
        for item_data in sec_data.items:
            ids = [v.id for v in (item_data.variants or []) if v.id is not None]
            if not ids:
                continue
            known = {v.id for v in items_by_id[item_data.id].variants} if item_data.id else set()
            if len(ids) != len(set(ids)):
                raise HTTPException(422, detail="Duplicate menu IDs.")
            if not set(ids) <= known:
                raise HTTPException(404, detail="Menu variant does not exist.")
''')
rep(f, '''            item.price = round_money(item_data.price, currency)
''', '''            if item_data.variants is not None:
                current = {v.id: v for v in item.variants}
                variants = []
                for position, data in enumerate(item_data.variants):
                    variant = current.get(data.id) or MenuItemVariant()
                    variant.name = data.name
                    variant.price = round_money(data.price, currency)
                    variant.position = position
                    variants.append(variant)
                item.variants = variants
            item.price = (min(v.price for v in item.variants) if item.variants
                          else round_money(item_data.price, currency))
''')

# ── zamówienia: wariant trafia do nazwy pozycji (snapshot), bez zmian w order_items
rep(B + "schemas/order.py",
    "    menu_item_id: Optional[str] = Field(None, max_length=100)\n",
    "    menu_item_id: Optional[str] = Field(None, max_length=100)\n"
    "    variant_id:   Optional[str] = Field(None, max_length=36)\n")
rep(B + "routers/order.py", '''        raise HTTPException(400, detail="Ta pozycja jest obecnie niedostępna.")
    return mi.name, mi.price''', '''        raise HTTPException(400, detail="Ta pozycja jest obecnie niedostępna.")
    if not mi.variants:
        if item_in.variant_id:
            raise HTTPException(400, detail="Wybrany wariant nie jest już dostępny.")
        return mi.name, mi.price
    if not item_in.variant_id:
        raise HTTPException(400, detail=f"Wybierz wariant pozycji „{mi.name}”.")
    variant = next((v for v in mi.variants if v.id == item_in.variant_id), None)
    if not variant:
        raise HTTPException(400, detail="Wybrany wariant nie jest już dostępny.")
    suffix = f" ({variant.name})"
    return mi.name[:200 - len(suffix)] + suffix, variant.price''')

after(B + "core/translations.py", '''            add(it.name)
            add(it.description)
''', '''            for v in it.variants:
                add(v.name)
''')

f = B + "schemas/site.py"
before(f, "class SiteMenuItemOut(BaseModel):", '''class SiteMenuVariantOut(BaseModel):
    id:    str
    name:  str
    price: float
    model_config = {"from_attributes": True}


''')
after(f, "    allergens:      List[str] = []\n",
      "    variants:       List[SiteMenuVariantOut] = []\n")

f = B + "routers/cafe_account.py"
rep(f, "from app.models.menu import MenuItem, MenuSection\n",
       "from app.models.menu import MenuItem, MenuItemVariant, MenuSection\n")
before(f, "    q(MenuItem).filter(MenuItem.section_id.in_(sections)).delete(**d)",
       "    menu_items = select(MenuItem.id).where(MenuItem.section_id.in_(sections))\n"
       "    q(MenuItemVariant).filter(MenuItemVariant.item_id.in_(menu_items)).delete(**d)\n")
rep(f, '"allergens": i.allergens or []} for i in s.items]}',
       '"allergens": i.allergens or [],\n'
       '                        "variants": [{"name": v.name, "price": v.price} for v in i.variants]}\n'
       '                       for i in s.items]}')

# ── SEO (SSR)
f = B + "core/seo_i18.py"
after(f, '        "allergens": "Alergeny",\n', '        "price_from": "od {price}",\n')
after(f, '        "allergens": "Allergens",\n', '        "price_from": "from {price}",\n')

f = B + "routers/seo.py"
rep(f, '''            "items": [i.model_copy(update={"name": tr(i.name), "description": tr(i.description)})
                      for i in sec.items],''', '''            "items": [i.model_copy(update={
                          "name": tr(i.name), "description": tr(i.description),
                          "variants": [v.model_copy(update={"name": tr(v.name)}) for v in i.variants],
                      }) for i in sec.items],''')
rep(f, '''            item["offers"] = {
                "@type": "Offer", "price": f"{i.price:.{exp}f}", "priceCurrency": cur,
                "availability": "https://schema.org/OutOfStock" if i.is_unavailable
                                else "https://schema.org/InStock",
            }''', '''            availability = ("https://schema.org/OutOfStock" if i.is_unavailable
                            else "https://schema.org/InStock")
            offers = [
                {"@type": "Offer", **({"name": name} if name else {}), "price": f"{price:.{exp}f}",
                 "priceCurrency": cur, "availability": availability}
                for name, price in ([(v.name, v.price) for v in i.variants] or [(None, i.price)])
            ]
            item["offers"] = offers if i.variants else offers[0]''')
rep(f, '''            if i.price > 0 and not i.is_unavailable:
                prices.append(i.price)''', '''            if not i.is_unavailable:
                prices += [p for p in ([v.price for v in i.variants] or [i.price]) if p > 0]''')
rep(f, '{"name": i.name, "description": i.description, "price": _fmt_price(i.price, cur, lang_code),',
       '{"name": i.name, "description": i.description,\n'
       '                 "price": (u["price_from"].format(price=_fmt_price(i.price, cur, lang_code))\n'
       '                           if i.variants else _fmt_price(i.price, cur, lang_code)),\n'
       '                 "variants": ", ".join(f"{v.name} – {_fmt_price(v.price, cur, lang_code)}"\n'
       '                                       for v in i.variants),')
after(f, "{% if i.description %}. {{ i.description }}{% endif %}",
      "{% if i.variants %} [{{ i.variants }}]{% endif %}")

# ═══ COMPANY ═══════════════════════════════════════════════════════════════

f = C + "components/MenuEditor.tsx"
before(f, "interface MenuItemDraft {", '''const MAX_VARIANTS = 6

interface VariantDraft {
  id: string
  serverId?: string
  name: string
  price: string
}

''')
after(f, "  allergens: string[]\n", "  variants: VariantDraft[]\n")
rep(f, "is_unavailable: false, allergens: [] }", "is_unavailable: false, allergens: [], variants: [] }")
before(f, "function emptySection(): MenuSectionDraft {", '''function minVariantPrice(variants: VariantDraft[]): number | null {
  const prices = variants.map(v => parseFloat(v.price)).filter(p => !isNaN(p))
  return prices.length ? Math.min(...prices) : null
}

''')
after(f, "      allergens: it.allergens ?? [],\n", '''      variants: (it.variants ?? []).map(v => ({ id: v.id, serverId: v.id, name: v.name, price: String(v.price) })),
''')
rep(f, "  allergens?: string[]\n}\n\ninterface ServerSection",
       "  allergens?: string[]\n  variants?: { id: string; name: string; price: number }[]\n}\n\ninterface ServerSection")
before(f, "// ── Main component ─", '''// ── Warianty ────────────────────────────────────────────────────────────────

function VariantList({ item, currency, step, onChange }: {
  item: MenuItemDraft
  currency: string
  step: string
  onChange: (patch: Partial<MenuItemDraft>) => void
}) {
  const { t } = useI18n()
  const { variants } = item
  const update = (id: string, patch: Partial<VariantDraft>) =>
    onChange({ variants: variants.map(v => v.id === id ? { ...v, ...patch } : v) })
  const add = () => onChange({
    // pierwszy wariant przejmuje dotychczasową cenę produktu
    variants: [...variants, { id: uid(), name: '', price: variants.length ? '' : item.price }],
  })
  const remove = (v: VariantDraft) => {
    const rest = variants.filter(x => x.id !== v.id)
    onChange(rest.length ? { variants: rest } : { variants: rest, price: v.price })
  }

  return (
    <div className="me-variants" role="group" aria-label={t('menuEditor.variants')}>
      {variants.length > 0 && (
        <span className="me-label">{t('menuEditor.variants')} ({variants.length}/{MAX_VARIANTS})</span>
      )}
      {variants.map(v => (
        <div key={v.id} className="me-variant">
          <input className="me-input me-variant__name" type="text" maxLength={50} value={v.name}
            aria-label={t('menuEditor.variantName')} placeholder={t('menuEditor.variantPlaceholder')}
            onChange={e => update(v.id, { name: e.target.value })} />
          <input className="me-input me-input--price me-variant__price" type="number" min="0" step={step}
            value={v.price} aria-label={t('menuEditor.price', { currency })}
            placeholder={t('menuEditor.price', { currency })}
            onChange={e => update(v.id, { price: e.target.value })} />
          <button type="button" className="me-remove-btn me-remove-item" onClick={() => remove(v)}
            title={t('menuEditor.removeVariant')} aria-label={t('menuEditor.removeVariant')}>
            <X size={13} />
          </button>
        </div>
      ))}
      {variants.length < MAX_VARIANTS && (
        <button type="button" className="link-btn me-variants__add" onClick={add}>
          <Plus size={13} /> {t('menuEditor.addVariant')}
        </button>
      )}
    </div>
  )
}

''')
rep(f, '''        const price = parseFloat(it.price)
        if (isNaN(price) || price < 0) {''', '''        const names = new Set<string>()
        for (const v of it.variants) {
          const name = v.name.trim().toLocaleLowerCase()
          if (!name) {
            setSaveError(t('menuEditor.err.variantName', { item: it.name }))
            return
          }
          if (names.has(name)) {
            setSaveError(t('menuEditor.err.variantDuplicate', { item: it.name }))
            return
          }
          names.add(name)
          const variantPrice = parseFloat(v.price)
          if (isNaN(variantPrice) || variantPrice < 0) {
            setSaveError(t('menuEditor.err.price', { section: sec.name, item: `${it.name} – ${v.name}` }))
            return
          }
        }
        const price = it.variants.length ? 0 : parseFloat(it.price)
        if (isNaN(price) || price < 0) {''')
rep(f, "            price: parseFloat(it.price),\n", '''            price: it.variants.length ? minVariantPrice(it.variants)! : parseFloat(it.price),
            variants: it.variants.map((v, vi) => ({
              id: v.serverId, name: v.name.trim(), price: parseFloat(v.price), position: vi,
            })),
''')
rep(f, "{t('menuEditor.price', { currency })}</label>",
       "{t(item.variants.length ? 'menuEditor.priceFrom' : 'menuEditor.price', { currency })}</label>")
rep(f, '''                          value={item.price}
''', '''                          value={item.variants.length ? String(minVariantPrice(item.variants) ?? '') : item.price}
                          disabled={item.variants.length > 0}
''')
before(f, '                    <div className="me-item-badges">',
       '''                    <VariantList item={item} currency={currency} step={exp === 0 ? '1' : '0.01'}
                      onChange={patch => updateItem(sec.id, item.id, patch)} />

''')

f = C + "components/Dashboard.tsx"
rep(f, "  allergens?: string[]\n}\n\ninterface ServerSection",
       "  allergens?: string[]\n  variants?: { id: string; name: string; price: number }[]\n}\n\ninterface ServerSection")
before(f, "                                  {!!item.allergens?.length && (",
       '''                                  {!!item.variants?.length && (
                                    <ul className="menu-item-preview__variants">
                                      {item.variants.map(v => (
                                        <li key={v.id}><span translate="no">{v.name}</span> <span>{money(v.price)}</span></li>
                                      ))}
                                    </ul>
                                  )}
''')
rep(f, "                                  {money(item.price)}\n",
       "                                  {item.variants?.length\n"
       "                                    ? t('menu.priceFrom', { price: money(item.price) })\n"
       "                                    : money(item.price)}\n")

KEYS = [
    ("menu.priceFrom", "od {price}", "from {price}"),
    ("menuEditor.priceFrom", "Cena od ({currency})", "Price from ({currency})"),
    ("menuEditor.variants", "Warianty", "Variants"),
    ("menuEditor.variantName", "Nazwa wariantu", "Variant name"),
    ("menuEditor.variantPlaceholder", "np. małe, waniliowy…", "e.g. small, vanilla…"),
    ("menuEditor.addVariant", "Dodaj wariant", "Add variant"),
    ("menuEditor.removeVariant", "Usuń wariant", "Remove variant"),
    ("menuEditor.err.variantName", "Pozycja „{item}” ma wariant bez nazwy.",
     "“{item}” has a variant without a name."),
    ("menuEditor.err.variantDuplicate", "Warianty pozycji „{item}” muszą mieć różne nazwy.",
     "Variants of “{item}” must have different names."),
]
for lang, idx, anchor in (("pl", 1, "  'menuEditor.addItem': 'Dodaj pozycję',\n"),
                          ("en", 2, "  'menuEditor.addItem': 'Add item',\n")):
    after(C + f"i18n/{lang}.ts", anchor, "".join(f"  '{k[0]}': '{k[idx]}',\n" for k in KEYS))
after(C + "i18n/en.ts", "  'Podaj przelicznik konwersji.': 'Enter the conversion rate.',\n",
      "  'Każdy wariant musi mieć nazwę.': 'Every variant must have a name.',\n"
      "  'Produkt może mieć maksymalnie 6 wariantów.': 'A product can have at most 6 variants.',\n"
      "  'Nazwy wariantów w produkcie muszą być różne.': 'Variant names within a product must be different.',\n")

CSS = '''
/* ── Warianty produktu ─────────────────────────── */
.me-variants { display: flex; flex-direction: column; gap: 0.5rem; align-items: flex-start; }
.me-variant { display: flex; align-items: center; gap: 0.5rem; width: 100%; padding-inline-start: 0.75rem; border-inline-start: 2px solid var(--border); }
.me-variant__name { flex: 1; min-width: 0; }
.me-variant__price { width: 100px; flex-shrink: 0; }
.me-variant .me-remove-item { margin-bottom: 0; }
.me-variants__add { display: inline-flex; align-items: center; gap: 0.3rem; font-size: 0.8125rem; }
.me-input:disabled { background: var(--surface-2); color: var(--text-muted); }
.menu-item-preview__variants { list-style: none; margin-top: 0.25rem; padding-inline-start: 0.75rem; border-inline-start: 2px solid var(--border-soft); font-size: 0.8125rem; color: var(--text-body); }
.menu-item-preview__variants li { display: flex; justify-content: space-between; gap: 1rem; max-width: 280px; }
'''

MIGRATION = '''"""menu item variants

Revision ID: menu_item_variants
Revises: {head}
Create Date: {date}
"""
from alembic import op
import sqlalchemy as sa

revision = "menu_item_variants"
down_revision = "{head}"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # W dev na SQLite tabelę mógł już utworzyć create_all.
    if sa.inspect(op.get_bind()).has_table("menu_item_variants"):
        return
    op.create_table(
        "menu_item_variants",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("item_id", sa.String(36),
                  sa.ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.String(50), nullable=False),
        sa.Column("price", sa.Numeric(12, 2), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
    )
    op.create_index("ix_menu_item_variants_item_id", "menu_item_variants", ["item_id"])


def downgrade() -> None:
    op.drop_table("menu_item_variants")
'''


def read(path):
    raw = (ROOT / path).read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def find_head():
    revisions, parents = set(), set()
    for file in (ROOT / "backend/alembic/versions").glob("*.py"):
        text = file.read_text(encoding="utf-8")
        rev = re.search(r"^revision\b[^=\n]*=\s*['\"]([^'\"]+)", text, re.M)
        down = re.search(r"^down_revision\b[^=\n]*=\s*(\([^)]*\)|.+)$", text, re.M)
        if rev:
            revisions.add(rev.group(1))
        if down:
            parents.update(re.findall(r"['\"]([^'\"]+)['\"]", down.group(1)))
    heads = revisions - parents
    return heads.pop() if len(heads) == 1 else None


def main():
    check = "--check" in sys.argv
    files, errors = {}, []
    try:
        if "MenuItemVariant" in read(B + "models/menu.py")[0]:
            sys.exit("Warianty są już naniesione.")
        for path, old, new in EDITS:
            if path not in files:
                files[path] = list(read(path))
            count = files[path][0].count(old)
            if count != 1:
                errors.append(f"{path}: fragment znaleziony {count} razy:\n    {old.strip()[:90]}")
                continue
            files[path][0] = files[path][0].replace(old, new)
        css = C + "index.css"
        files[css] = list(read(css))
        files[css][0] += CSS
    except FileNotFoundError as e:
        sys.exit(f"Brak pliku: {e.filename}. Uruchom w katalogu głównym repo.")

    head = find_head()
    if not head:
        errors.append("alembic: nie udało się ustalić jednego head w backend/alembic/versions.")
    if errors:
        sys.exit("Nic nie zmieniono:\n- " + "\n- ".join(errors))
    if check:
        print(f"OK: {len(files)} plików do zmiany, migracja po '{head}'.")
        return
    for path, (text, crlf) in files.items():
        (ROOT / path).write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))
    migration = ROOT / "backend/alembic/versions/menu_item_variants.py"
    migration.write_text(MIGRATION.format(head=head, date=datetime.now()), encoding="utf-8")
    print(f"Zmieniono {len(files)} plików i dodano {migration.name}.")


if __name__ == "__main__":
    main()

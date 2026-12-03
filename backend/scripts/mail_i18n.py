"""python scripts/mail_i18n.py stubs   # tworzy puste pliki dla wszystkich języków z languages.py
python scripts/mail_i18n.py check   # raport kompletności i zgodności {placeholderów}"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.languages import LANGUAGES  # noqa: E402
from app.core import mail_i18n  # noqa: E402

PH = re.compile(r"\{(\w+)\}")
DIR = Path(mail_i18n.__path__[0])


def stubs() -> None:
    base = mail_i18n.load_strings("en")
    created = 0
    for code, lang in sorted(LANGUAGES.items()):
        path = DIR / f"{code}.py"
        if path.exists():
            continue
        lines = [f'"""Maile — {lang.name_en} ({lang.native}). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""',
                 "STRINGS = {"]
        for k, v in base.items():
            ref = v.replace("\n", " ⏎ ")
            lines.append(f'    "{k}": "",  # EN: {ref}')
        lines.append("}")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        created += 1
    print(f"Utworzono {created} plików w {DIR}")


def check() -> None:
    base = mail_i18n.load_strings("en")
    ready = mail_i18n.available_languages()
    for code in sorted(LANGUAGES):
        s = mail_i18n.load_strings(code)
        if s is None:
            print(f"{code:<4} brak pliku")
            continue
        missing = [k for k in base if not s.get(k)]
        bad = [k for k in base if s.get(k) and set(PH.findall(s[k])) != set(PH.findall(base[k]))]
        extra = [k for k in s if k not in base]
        state = "AKTYWNY" if code in ready and not bad else "nieaktywny"
        print(f"{code:<4} {state:<11} brakuje={len(missing):<3} zły_placeholder={bad or '-'} nadmiarowe={extra or '-'}")


if __name__ == "__main__":
    {"stubs": stubs, "check": check}.get(sys.argv[1] if len(sys.argv) > 1 else "", check)()
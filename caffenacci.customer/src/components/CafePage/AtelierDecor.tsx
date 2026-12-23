// Dekoracje motywu „Atelier”. Style: themes/atelier.css
import ResponsiveImage, { IMAGE_WIDTHS } from '../ResponsiveImage'

/** Tło hero: pierwsze zdjęcie z galerii, a gdy go nie ma — same łuki. */
export function AtelierBackdrop({ image }: { image?: string }) {
  return (
    <div className="at-backdrop" aria-hidden="true">
      {image
        ? <ResponsiveImage src={image} alt="" widths={IMAGE_WIDTHS.gallery} sizes="100vw" priority />
        : <div className="at-arches"><i /><i /><i /></div>}
    </div>
  )
}

/** Przesuwająca się wstęga z nazwą kawiarni i miastem. */
export function AtelierRibbon({ name, city }: { name: string; city: string }) {
  // dwie identyczne połowy = płynna pętla
  const half = Array.from({ length: 6 }, (_, i) => (
    <span key={i}><b>{name}</b><i>✦</i>{city}<i>✦</i></span>
  ))
  return (
    <div className="at-ribbon" aria-hidden="true">
      <div className="at-ribbon__track"><div>{half}</div><div>{half}</div></div>
    </div>
  )
}

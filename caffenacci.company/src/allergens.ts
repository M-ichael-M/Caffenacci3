// Klucze i kolejność muszą być zsynchronizowane z backend/app/schemas/allergens.py.
// Etykiety pochodzą ze słowników i18n: `allergen.<key>`.
export const ALLERGEN_KEYS = [
  'gluten', 'crustaceans', 'eggs', 'fish', 'peanuts', 'soy', 'milk',
  'nuts', 'celery', 'mustard', 'sesame', 'sulphites', 'lupin', 'molluscs',
] as const

/** Dodaje lub usuwa alergen, zachowując kolejność katalogu. */
export function toggleAllergen(selected: string[], key: string): string[] {
  return ALLERGEN_KEYS.filter(k => (k === key) !== selected.includes(k))
}

// Buduje ciało PUT /profile z odpowiedzi GET /profile — dokładnie to samo,
// co wysyła ProfileTab.handleSave. Pozwala zmienić jedno pole (np. dane
// właściciela) bez dotykania reszty profilu.

interface Hours { day_of_week: number; open_time: string | null; close_time: string | null }
interface Social { platform: string; url: string; label: string | null; visible: boolean }
interface Employee { id?: string; full_name: string; role: string; bio: string | null; visible: boolean; email: string | null }
interface Badge { key: string; featured: boolean }

export interface ProfileData {
  owner_name: string
  phone: string
  cafe_name: string
  city: string
  street: string
  building_number: string
  postal_code?: string | null
  contact_email: string | null
  contact_email_visible: boolean
  contact_phone: string | null
  contact_phone_visible: boolean
  description: string | null
  description_visible: boolean
  latitude: number | null
  longitude: number | null
  location_visible: boolean
  location_show_map: boolean
  location_show_gmaps_link: boolean
  gallery_visible: boolean
  weekly_hours: Hours[]
  social_links: Social[]
  employees?: Employee[]
  badges?: Badge[]
}

export function buildProfileBody(d: ProfileData, patch: Partial<Pick<ProfileData, 'owner_name' | 'phone'>> = {}) {
  return {
    owner_name: patch.owner_name ?? d.owner_name,
    phone: patch.phone ?? d.phone,
    cafe_name: d.cafe_name,
    city: d.city,
    street: d.street,
    building_number: d.building_number,
    postal_code: d.postal_code?.trim() || null,
    contact_email: d.contact_email?.trim() || null,
    contact_email_visible: d.contact_email_visible,
    contact_phone: d.contact_phone?.trim() || null,
    contact_phone_visible: d.contact_phone_visible,
    description: d.description?.trim() || null,
    description_visible: d.description_visible,
    latitude: d.latitude,
    longitude: d.longitude,
    location_visible: d.location_visible,
    location_show_map: d.location_show_map,
    location_show_gmaps_link: d.location_show_gmaps_link,
    gallery_visible: d.gallery_visible,
    weekly_hours: d.weekly_hours,
    social_links: d.social_links
      .filter(s => s.url.trim())
      .map((s, i) => ({ platform: s.platform, url: s.url.trim(), label: s.label?.trim() || null, visible: s.visible, position: i })),
    employees: (d.employees ?? [])
      .filter(e => e.full_name.trim() && e.role.trim())
      .map((e, i) => ({
        id: e.id, full_name: e.full_name.trim(), role: e.role.trim(), bio: e.bio?.trim() || null,
        visible: e.visible, position: i, email: e.email ?? null,
      })),
    badges: (d.badges ?? []).map((b, i) => ({ key: b.key, featured: b.featured, position: i })),
  }
}
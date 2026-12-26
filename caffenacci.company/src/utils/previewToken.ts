import { API_URL } from '../config'

export async function ensurePreviewSession(authToken: string): Promise<boolean> {
  try {
    const res = await fetch(`${API_URL}/site/preview-session`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${authToken}` },
      credentials: 'include',
    })
    return res.ok
  } catch {
    return false
  }
}

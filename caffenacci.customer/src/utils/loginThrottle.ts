// Tylko hamulec w przeglądarce. Właściwy limit musi egzekwować backend.
const KEY = 'caffenacci_login_fail'
const MAX_FAILS = 10
const PAUSE_S = 5 * 60

function read(): { n: number; until: number } {
  try { return { n: 0, until: 0, ...JSON.parse(localStorage.getItem(KEY) ?? '{}') } } catch { return { n: 0, until: 0 } }
}
export const loginWaitSeconds = () => Math.max(0, Math.ceil((read().until - Date.now()) / 1000))
export const resetLoginFailures = () => localStorage.removeItem(KEY)

/** Zwraca liczbę sekund przerwy (0 = można próbować dalej). */
export function noteLoginFailure(res: Response): number {
  let pause = 0
  let n = read().n
  if (res.status === 429) pause = Number(res.headers.get('Retry-After')) || PAUSE_S
  else if (res.status === 400 || res.status === 401) {
    if (++n >= MAX_FAILS) { pause = PAUSE_S; n = 0 }
  } else return 0
  localStorage.setItem(KEY, JSON.stringify({ n, until: pause ? Date.now() + pause * 1000 : 0 }))
  return pause
}

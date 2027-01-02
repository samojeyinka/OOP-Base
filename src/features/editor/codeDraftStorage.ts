const DRAFT_KEY_PREFIX = 'oopbase-draft:'

export function getCodeDraft(problemSlug: string): string | null {
  try {
    return window.localStorage.getItem(`${DRAFT_KEY_PREFIX}${problemSlug}`)
  } catch {
    return null
  }
}

export function saveCodeDraft(problemSlug: string, code: string): void {
  try {
    window.localStorage.setItem(`${DRAFT_KEY_PREFIX}${problemSlug}`, code)
  } catch {
    return
  }
}

export function clearCodeDraft(problemSlug: string): void {
  try {
    window.localStorage.removeItem(`${DRAFT_KEY_PREFIX}${problemSlug}`)
  } catch {
    return
  }
}

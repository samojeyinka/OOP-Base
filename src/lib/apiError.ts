import axios from 'axios'
import type { ApiErrorPayload } from '../types/api'

export class ApiClientError extends Error {
  readonly status: number | null
  readonly code: string | null

  constructor(message: string, status: number | null = null, code: string | null = null) {
    super(message)
    this.name = 'ApiClientError'
    this.status = status
    this.code = code
  }
}

export function normalizeApiError(error: unknown): ApiClientError {
  if (error instanceof ApiClientError) {
    return error
  }

  if (axios.isAxiosError<ApiErrorPayload>(error)) {
    const status = error.response?.status ?? null
    const payload = error.response?.data
    const message =
      payload?.detail ??
      payload?.message ??
      (error.code === 'ECONNABORTED'
        ? 'The request timed out. Please try again.'
        : error.message || 'An unexpected network error occurred.')

    return new ApiClientError(message, status, payload?.code ?? error.code ?? null)
  }

  if (error instanceof Error) {
    return new ApiClientError(error.message)
  }

  return new ApiClientError('An unexpected error occurred.')
}

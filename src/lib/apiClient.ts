import axios from 'axios'
import type { InternalAxiosRequestConfig } from 'axios'
import { normalizeApiError } from './apiError'

type TokenProvider = () => string | null
type UnauthorizedHandler = () => void

let getAccessToken: TokenProvider = () => null
let onUnauthorized: UnauthorizedHandler | null = null

export function configureApiAuth(options: {
  getToken: TokenProvider
  onUnauthorized?: UnauthorizedHandler
}): void {
  getAccessToken = options.getToken
  onUnauthorized = options.onUnauthorized ?? null
}

const baseURL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

export const apiClient = axios.create({
  baseURL,
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json',
  },
})

apiClient.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  const token = getAccessToken()
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

apiClient.interceptors.response.use(
  (response) => response,
  (error: unknown) => {
    const normalized = normalizeApiError(error)
    if (normalized.status === 401 && onUnauthorized) {
      onUnauthorized()
    }
    return Promise.reject(normalized)
  },
)

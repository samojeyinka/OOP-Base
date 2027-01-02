import { apiClient } from '../../lib/apiClient'
import type {
  AuthTokenResponse,
  AuthUser,
  LoginPayload,
  RegisterPayload,
} from '../../types/auth'

export async function registerRequest(payload: RegisterPayload): Promise<AuthTokenResponse> {
  const response = await apiClient.post<AuthTokenResponse>('/auth/register', payload)
  return response.data
}

export async function loginRequest(payload: LoginPayload): Promise<AuthTokenResponse> {
  const response = await apiClient.post<AuthTokenResponse>('/auth/login', payload)
  return response.data
}

export async function logoutRequest(): Promise<void> {
  await apiClient.post('/auth/logout')
}

export async function fetchCurrentUser(): Promise<AuthUser> {
  const response = await apiClient.get<AuthUser>('/auth/me')
  return response.data
}

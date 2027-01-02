import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import type { ReactNode } from 'react'
import { configureApiAuth } from '../../lib/apiClient'
import { clearStoredToken, getStoredToken, setStoredToken } from '../../lib/tokenStorage'
import type { AuthUser, LoginPayload, RegisterPayload } from '../../types/auth'
import { fetchCurrentUser, loginRequest, logoutRequest, registerRequest } from './authApi'
import { AuthContext } from './authContextValue'
import type { AuthContextValue } from './authContextValue'

export function AuthProvider({ children }: { children: ReactNode }) {
  const [token, setToken] = useState<string | null>(() => getStoredToken())
  const [user, setUser] = useState<AuthUser | null>(null)
  const [isInitializing, setIsInitializing] = useState<boolean>(() => Boolean(getStoredToken()))
  const tokenRef = useRef<string | null>(token)

  useEffect(() => {
    tokenRef.current = token
  }, [token])

  const clearSession = useCallback(() => {
    clearStoredToken()
    tokenRef.current = null
    setToken(null)
    setUser(null)
  }, [])

  useEffect(() => {
    configureApiAuth({
      getToken: () => tokenRef.current,
      onUnauthorized: clearSession,
    })
  }, [clearSession])

  useEffect(() => {
    const existingToken = getStoredToken()
    if (!existingToken) {
      setIsInitializing(false)
      return
    }

    let isCancelled = false
    fetchCurrentUser()
      .then((currentUser) => {
        if (!isCancelled) {
          setUser(currentUser)
        }
      })
      .catch(() => {
        if (!isCancelled) {
          clearSession()
        }
      })
      .finally(() => {
        if (!isCancelled) {
          setIsInitializing(false)
        }
      })

    return () => {
      isCancelled = true
    }
  }, [clearSession])

  const applySession = useCallback((nextToken: string, nextUser: AuthUser) => {
    setStoredToken(nextToken)
    tokenRef.current = nextToken
    setToken(nextToken)
    setUser(nextUser)
  }, [])

  const login = useCallback(
    async (payload: LoginPayload) => {
      const response = await loginRequest(payload)
      applySession(response.access_token, response.user)
    },
    [applySession],
  )

  const register = useCallback(
    async (payload: RegisterPayload) => {
      const response = await registerRequest(payload)
      applySession(response.access_token, response.user)
    },
    [applySession],
  )

  const logout = useCallback(async () => {
    try {
      if (tokenRef.current) {
        await logoutRequest()
      }
    } finally {
      clearSession()
    }
  }, [clearSession])

  const value = useMemo<AuthContextValue>(
    () => ({
      user,
      token,
      isAuthenticated: Boolean(user && token),
      isInitializing,
      login,
      register,
      logout,
    }),
    [user, token, isInitializing, login, register, logout],
  )

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

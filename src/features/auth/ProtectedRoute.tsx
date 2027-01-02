import { Navigate, Outlet, useLocation } from 'react-router-dom'
import { LoadingState } from '../../components/common'
import { ROUTES } from '../../lib/routes'
import { useAuth } from './useAuth'

export function ProtectedRoute() {
  const { isAuthenticated, isInitializing } = useAuth()
  const location = useLocation()

  if (isInitializing) {
    return <LoadingState label="Checking your session..." fullHeight />
  }

  if (!isAuthenticated) {
    return <Navigate to={ROUTES.login} state={{ from: location }} replace />
  }

  return <Outlet />
}

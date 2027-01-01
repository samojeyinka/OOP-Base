import { LogOut, Menu, Moon, Sun, User } from 'lucide-react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../../features/auth/useAuth'
import { useTheme } from '../../hooks/useTheme'
import { ROUTES } from '../../lib/routes'
import { Badge, Button } from '../common'

export interface TopBarProps {
  onOpenMenu: () => void
}

export function TopBar({ onOpenMenu }: TopBarProps) {
  const { theme, toggleTheme } = useTheme()
  const { user, isAuthenticated, logout } = useAuth()
  const navigate = useNavigate()

  async function handleLogout() {
    await logout()
    navigate(ROUTES.login, { replace: true })
  }

  return (
    <header className="sticky top-0 z-20 flex h-16 items-center justify-between border-b border-line bg-canvas/90 px-4 backdrop-blur sm:px-6 lg:px-8">
      <div className="flex items-center gap-3">
        <button
          type="button"
          onClick={onOpenMenu}
          className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-line bg-surface text-ink-secondary hover:bg-hover hover:text-ink lg:hidden"
          aria-label="Open navigation menu"
        >
          <Menu className="h-4 w-4" aria-hidden="true" />
        </button>
        <Badge variant="info">Python 3.13</Badge>
      </div>

      <div className="flex items-center gap-2">
        <button
          type="button"
          onClick={toggleTheme}
          className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-line bg-surface text-ink-secondary transition-colors hover:border-line-strong hover:bg-hover hover:text-ink"
          aria-label={theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'}
        >
          {theme === 'dark' ? (
            <Sun className="h-4 w-4" aria-hidden="true" />
          ) : (
            <Moon className="h-4 w-4" aria-hidden="true" />
          )}
        </button>

        {isAuthenticated && user ? (
          <>
            <Link
              to={ROUTES.profile}
              className="inline-flex h-9 items-center gap-2 rounded-lg border border-line bg-surface px-3 text-sm font-medium text-ink transition-colors hover:border-line-strong hover:bg-hover"
            >
              <User className="h-4 w-4 text-accent" aria-hidden="true" />
              <span className="hidden sm:inline">{user.full_name}</span>
            </Link>
            <Button
              variant="ghost"
              size="sm"
              onClick={handleLogout}
              aria-label="Sign out"
              className="h-9 px-2.5"
            >
              <LogOut className="h-4 w-4" aria-hidden="true" />
            </Button>
          </>
        ) : (
          <>
            <Link
              to={ROUTES.login}
              className="inline-flex h-9 items-center justify-center rounded-lg border border-line bg-surface px-3.5 text-sm font-medium text-ink transition-colors hover:border-line-strong hover:bg-hover"
            >
              Sign in
            </Link>
            <Link
              to={ROUTES.register}
              className="hidden h-9 items-center justify-center rounded-lg bg-accent px-3.5 text-sm font-medium text-slate-950 transition-colors hover:bg-accent-hover sm:inline-flex"
            >
              Get started
            </Link>
          </>
        )}
      </div>
    </header>
  )
}

import { Calendar, LogOut, Mail } from 'lucide-react'
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Badge, Button, Card, PageHeader } from '../components/common'
import { useAuth } from '../features/auth/useAuth'
import { ROUTES } from '../lib/routes'

function getInitials(fullName: string): string {
  return fullName
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0]?.toUpperCase() ?? '')
    .join('')
}

function formatDate(value: string): string {
  const parsed = new Date(value)
  if (Number.isNaN(parsed.getTime())) {
    return value
  }
  return parsed.toLocaleDateString(undefined, {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

export function ProfilePage() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const [isLoggingOut, setIsLoggingOut] = useState(false)

  if (!user) {
    return null
  }

  async function handleLogout() {
    setIsLoggingOut(true)
    try {
      await logout()
      navigate(ROUTES.login, { replace: true })
    } finally {
      setIsLoggingOut(false)
    }
  }

  return (
    <div className="space-y-6">
      <PageHeader
        title="Profile"
        description="Manage your account details and active session."
        actions={
          <Button
            variant="danger"
            size="sm"
            isLoading={isLoggingOut}
            onClick={handleLogout}
          >
            <LogOut className="h-4 w-4" aria-hidden="true" />
            Sign out
          </Button>
        }
      />

      <Card className="flex flex-col gap-6 sm:flex-row sm:items-center">
        <div className="flex h-16 w-16 shrink-0 items-center justify-center rounded-2xl border border-accent/30 bg-accent-soft font-mono text-xl font-semibold text-accent">
          {getInitials(user.full_name)}
        </div>
        <div className="space-y-2">
          <div className="flex flex-wrap items-center gap-2">
            <h2 className="text-xl font-semibold text-ink">{user.full_name}</h2>
            <Badge variant="success">Active</Badge>
          </div>
          <div className="flex flex-wrap gap-x-6 gap-y-1 text-sm text-ink-secondary">
            <span className="inline-flex items-center gap-1.5">
              <Mail className="h-4 w-4 text-ink-muted" aria-hidden="true" />
              {user.email}
            </span>
            <span className="inline-flex items-center gap-1.5">
              <Calendar className="h-4 w-4 text-ink-muted" aria-hidden="true" />
              Joined {formatDate(user.created_at)}
            </span>
          </div>
        </div>
      </Card>
    </div>
  )
}

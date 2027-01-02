import { zodResolver } from '@hookform/resolvers/zod'
import { Lock, Mail } from 'lucide-react'
import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { Link, Navigate, useLocation, useNavigate } from 'react-router-dom'
import { Button, Card, Input } from '../components/common'
import { useAuth } from '../features/auth/useAuth'
import { loginSchema } from '../features/auth/schemas'
import type { LoginFormValues } from '../features/auth/schemas'
import { ApiClientError } from '../lib/apiError'
import { ROUTES } from '../lib/routes'

interface RedirectState {
  from?: {
    pathname: string
  }
}

export function LoginPage() {
  const { isAuthenticated, login } = useAuth()
  const navigate = useNavigate()
  const location = useLocation()
  const [serverError, setServerError] = useState<string | null>(null)

  const state = location.state as RedirectState | null
  const destination = state?.from?.pathname || ROUTES.dashboard

  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<LoginFormValues>({
    resolver: zodResolver(loginSchema),
    defaultValues: { email: '', password: '' },
  })

  if (isAuthenticated) {
    return <Navigate to={destination} replace />
  }

  async function onSubmit(values: LoginFormValues) {
    setServerError(null)
    try {
      await login(values)
      navigate(destination, { replace: true })
    } catch (error) {
      if (error instanceof ApiClientError) {
        setServerError(error.message)
      } else {
        setServerError('Unable to sign in right now. Please try again.')
      }
    }
  }

  return (
    <div className="mx-auto w-full max-w-md py-6">
      <Card className="space-y-6 p-6 sm:p-8">
        <div className="space-y-1.5">
          <h1 className="text-2xl font-semibold tracking-tight text-ink">Sign in</h1>
          <p className="text-sm text-ink-secondary">
            Continue your Python OOP learning paths and submissions.
          </p>
        </div>

        {serverError ? (
          <div
            role="alert"
            className="rounded-lg border border-danger/30 bg-danger-soft px-3.5 py-2.5 text-sm text-danger"
          >
            {serverError}
          </div>
        ) : null}

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4" noValidate>
          <Input
            label="Email"
            type="email"
            autoComplete="email"
            placeholder="you@example.com"
            leadingIcon={<Mail className="h-4 w-4" />}
            error={errors.email?.message}
            {...register('email')}
          />

          <Input
            label="Password"
            type="password"
            autoComplete="current-password"
            placeholder="Enter your password"
            leadingIcon={<Lock className="h-4 w-4" />}
            error={errors.password?.message}
            {...register('password')}
          />

          <Button type="submit" size="lg" isLoading={isSubmitting} className="w-full">
            Sign in
          </Button>
        </form>

        <p className="text-center text-sm text-ink-secondary">
          Don&apos;t have an account?{' '}
          <Link to={ROUTES.register} className="font-medium text-accent hover:underline">
            Create one
          </Link>
        </p>
      </Card>
    </div>
  )
}

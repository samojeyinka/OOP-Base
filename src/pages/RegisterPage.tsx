import { zodResolver } from '@hookform/resolvers/zod'
import { Lock, Mail, User } from 'lucide-react'
import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { Link, Navigate, useNavigate } from 'react-router-dom'
import { Button, Card, Input } from '../components/common'
import { useAuth } from '../features/auth/useAuth'
import { registerSchema } from '../features/auth/schemas'
import type { RegisterFormValues } from '../features/auth/schemas'
import { ApiClientError } from '../lib/apiError'
import { ROUTES } from '../lib/routes'

export function RegisterPage() {
  const { isAuthenticated, register: registerAccount } = useAuth()
  const navigate = useNavigate()
  const [serverError, setServerError] = useState<string | null>(null)

  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<RegisterFormValues>({
    resolver: zodResolver(registerSchema),
    defaultValues: {
      full_name: '',
      email: '',
      password: '',
      confirm_password: '',
    },
  })

  if (isAuthenticated) {
    return <Navigate to={ROUTES.dashboard} replace />
  }

  async function onSubmit(values: RegisterFormValues) {
    setServerError(null)
    try {
      await registerAccount({
        full_name: values.full_name,
        email: values.email,
        password: values.password,
      })
      navigate(ROUTES.dashboard, { replace: true })
    } catch (error) {
      if (error instanceof ApiClientError) {
        setServerError(error.message)
      } else {
        setServerError('Unable to create your account right now. Please try again.')
      }
    }
  }

  return (
    <div className="mx-auto w-full max-w-md py-6">
      <Card className="space-y-6 p-6 sm:p-8">
        <div className="space-y-1.5">
          <h1 className="text-2xl font-semibold tracking-tight text-ink">Create account</h1>
          <p className="text-sm text-ink-secondary">
            Start solving practical Python OOP exercises and tracking progress.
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
            label="Full name"
            type="text"
            autoComplete="name"
            placeholder="Ada Lovelace"
            leadingIcon={<User className="h-4 w-4" />}
            error={errors.full_name?.message}
            {...register('full_name')}
          />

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
            autoComplete="new-password"
            placeholder="At least 8 chars with a letter and number"
            leadingIcon={<Lock className="h-4 w-4" />}
            error={errors.password?.message}
            {...register('password')}
          />

          <Input
            label="Confirm password"
            type="password"
            autoComplete="new-password"
            placeholder="Re-enter your password"
            leadingIcon={<Lock className="h-4 w-4" />}
            error={errors.confirm_password?.message}
            {...register('confirm_password')}
          />

          <Button type="submit" size="lg" isLoading={isSubmitting} className="w-full">
            Create account
          </Button>
        </form>

        <p className="text-center text-sm text-ink-secondary">
          Already have an account?{' '}
          <Link to={ROUTES.login} className="font-medium text-accent hover:underline">
            Sign in
          </Link>
        </p>
      </Card>
    </div>
  )
}

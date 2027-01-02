import { ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Card } from '../../../components/common'
import { ROUTES } from '../../../lib/routes'
import { ProgressBar } from './ProgressBar'

export interface WelcomeHeaderProps {
  fullName: string
  solved: number
  total: number
  completionPercentage: number
}

export function WelcomeHeader({
  fullName,
  solved,
  total,
  completionPercentage,
}: WelcomeHeaderProps) {
  const firstName = fullName.trim().split(/\s+/)[0] || fullName

  return (
    <Card className="flex flex-col gap-6 p-6 lg:flex-row lg:items-center lg:justify-between">
      <div className="max-w-xl space-y-2">
        <p className="font-mono text-xs uppercase tracking-wider text-accent">Overview</p>
        <h1 className="text-2xl font-semibold tracking-tight text-ink sm:text-3xl">
          Welcome back, {firstName}
        </h1>
        <p className="text-sm text-ink-secondary">
          You have solved{' '}
          <span className="font-mono font-medium text-ink">
            {solved}/{total}
          </span>{' '}
          Python OOP problems ({completionPercentage.toFixed(0)}% complete).
        </p>
        <ProgressBar
          value={solved}
          max={total}
          label="Overall problem completion"
          className="mt-3 max-w-md"
        />
      </div>

      <div className="flex flex-wrap items-center gap-2.5">
        <Link
          to={ROUTES.problems}
          className="inline-flex h-10 items-center justify-center gap-2 rounded-lg bg-accent px-4 text-sm font-medium text-slate-950 transition-colors hover:bg-accent-hover"
        >
          Browse Problems
          <ArrowRight className="h-4 w-4" aria-hidden="true" />
        </Link>
        <Link
          to={ROUTES.topics}
          className="inline-flex h-10 items-center justify-center rounded-lg border border-line bg-elevated px-4 text-sm font-medium text-ink transition-colors hover:border-line-strong hover:bg-hover"
        >
          View Topics
        </Link>
      </div>
    </Card>
  )
}

import { ArrowLeft, ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { ROUTES } from '../../../lib/routes'
import type { ProblemSummary } from '../../../types/problem'

export interface ProblemNavigationProps {
  previous: ProblemSummary | null
  next: ProblemSummary | null
}

export function ProblemNavigation({ previous, next }: ProblemNavigationProps) {
  if (!previous && !next) {
    return null
  }

  return (
    <nav
      aria-label="Problem navigation"
      className="grid gap-3 border-t border-line pt-6 sm:grid-cols-2"
    >
      <div>
        {previous ? (
          <Link
            to={`${ROUTES.problems}/${encodeURIComponent(previous.slug)}`}
            className="group flex flex-col gap-1 rounded-xl border border-line bg-surface p-4 transition-colors hover:border-line-strong hover:bg-elevated"
          >
            <span className="inline-flex items-center gap-1.5 text-xs text-ink-muted">
              <ArrowLeft className="h-3.5 w-3.5 transition-transform group-hover:-translate-x-0.5" aria-hidden="true" />
              Previous problem
            </span>
            <span className="truncate text-sm font-semibold text-ink group-hover:text-accent">
              {previous.title}
            </span>
          </Link>
        ) : null}
      </div>

      <div>
        {next ? (
          <Link
            to={`${ROUTES.problems}/${encodeURIComponent(next.slug)}`}
            className="group flex flex-col items-end gap-1 rounded-xl border border-line bg-surface p-4 text-right transition-colors hover:border-line-strong hover:bg-elevated"
          >
            <span className="inline-flex items-center gap-1.5 text-xs text-ink-muted">
              Next problem
              <ArrowRight className="h-3.5 w-3.5 transition-transform group-hover:translate-x-0.5" aria-hidden="true" />
            </span>
            <span className="truncate text-sm font-semibold text-ink group-hover:text-accent">
              {next.title}
            </span>
          </Link>
        ) : null}
      </div>
    </nav>
  )
}

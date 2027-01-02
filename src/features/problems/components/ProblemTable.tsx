import { ArrowRight, Clock } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge } from '../../../components/common'
import { ROUTES } from '../../../lib/routes'
import type { ProblemSummary } from '../../../types/problem'

export interface ProblemTableProps {
  problems: ProblemSummary[]
}

export function ProblemTable({ problems }: ProblemTableProps) {
  return (
    <div className="overflow-hidden rounded-xl border border-line bg-surface">
      <div className="hidden grid-cols-12 gap-4 border-b border-line bg-elevated px-5 py-3 text-xs font-medium uppercase tracking-wider text-ink-muted md:grid">
        <span className="col-span-5">Problem</span>
        <span className="col-span-3">Topic</span>
        <span className="col-span-2">Difficulty</span>
        <span className="col-span-2 text-right">Estimate</span>
      </div>

      <ul className="divide-y divide-line">
        {problems.map((problem) => (
          <li key={problem.id}>
            <Link
              to={`${ROUTES.problems}/${encodeURIComponent(problem.slug)}`}
              className="group grid grid-cols-1 gap-3 px-5 py-4 transition-colors hover:bg-elevated md:grid-cols-12 md:items-center md:gap-4"
            >
              <div className="min-w-0 space-y-1 md:col-span-5">
                <p className="flex items-center gap-1.5 text-sm font-semibold text-ink transition-colors group-hover:text-accent">
                  <span className="truncate">{problem.title}</span>
                  <ArrowRight className="h-3.5 w-3.5 shrink-0 opacity-0 transition-opacity group-hover:opacity-100" aria-hidden="true" />
                </p>
                <p className="line-clamp-1 text-xs text-ink-secondary">{problem.summary}</p>
                <div className="flex flex-wrap gap-1.5 pt-1">
                  {problem.concepts.slice(0, 3).map((concept) => (
                    <span
                      key={concept}
                      className="rounded border border-line bg-canvas px-1.5 py-0.5 font-mono text-[11px] text-ink-muted"
                    >
                      {concept}
                    </span>
                  ))}
                </div>
              </div>

              <div className="text-xs font-medium text-ink-secondary md:col-span-3">
                {problem.topic_title}
              </div>

              <div className="md:col-span-2">
                <Badge variant={problem.difficulty}>{problem.difficulty}</Badge>
              </div>

              <div className="flex items-center gap-1.5 font-mono text-xs text-ink-muted md:col-span-2 md:justify-end">
                <Clock className="h-3.5 w-3.5" aria-hidden="true" />
                <span>{problem.estimated_minutes}m</span>
              </div>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  )
}

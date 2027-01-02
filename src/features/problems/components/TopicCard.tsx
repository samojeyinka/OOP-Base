import { ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge } from '../../../components/common'
import { ROUTES } from '../../../lib/routes'
import type { TopicSummary } from '../../../types/problem'

export interface TopicCardProps {
  topic: TopicSummary
}

export function TopicCard({ topic }: TopicCardProps) {
  return (
    <Link
      to={`${ROUTES.problems}?topic=${encodeURIComponent(topic.slug)}`}
      className="group flex flex-col justify-between gap-5 rounded-xl border border-line bg-surface p-5 transition-colors hover:border-line-strong hover:bg-elevated"
    >
      <div className="space-y-3">
        <div className="flex items-center justify-between gap-2">
          <span className="font-mono text-xs text-ink-muted">
            {String(topic.order).padStart(2, '0')}
          </span>
          <Badge variant={topic.level}>{topic.level}</Badge>
        </div>
        <div className="space-y-1.5">
          <h2 className="text-base font-semibold text-ink transition-colors group-hover:text-accent">
            {topic.title}
          </h2>
          <p className="text-sm leading-relaxed text-ink-secondary">{topic.description}</p>
        </div>
      </div>

      <div className="flex items-center justify-between border-t border-line pt-3.5 text-xs">
        <span className="font-mono text-ink-muted">
          {topic.problem_count} / {topic.target_problem_count} problems live
        </span>
        <span className="inline-flex items-center gap-1 font-medium text-accent">
          View
          <ArrowRight className="h-3.5 w-3.5 transition-transform group-hover:translate-x-0.5" aria-hidden="true" />
        </span>
      </div>
    </Link>
  )
}

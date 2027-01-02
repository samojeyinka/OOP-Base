import { TrendingUp } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function ProgressPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Progress"
        description="Review your solved problems, topic mastery, and submission outcomes."
      />
      <EmptyState
        icon={<TrendingUp className="h-5 w-5" aria-hidden="true" />}
        title="No progress recorded yet"
        description="Submission history and topic completion metrics will populate here as you solve problems."
      />
    </div>
  )
}

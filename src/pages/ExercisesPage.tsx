import { Code2 } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function ExercisesPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Problems"
        description="Filter practical Python OOP problems by topic and difficulty."
      />
      <EmptyState
        icon={<Code2 className="h-5 w-5" aria-hidden="true" />}
        title="Problem list not connected yet"
        description="Browse, search, and solve interactive Python OOP problems here once the problems API is available."
      />
    </div>
  )
}

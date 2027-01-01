import { Code2 } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function ExercisesPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Exercises"
        description="Filter practical Python OOP challenges by topic and difficulty."
      />
      <EmptyState
        icon={<Code2 className="h-5 w-5" aria-hidden="true" />}
        title="Exercise library not connected yet"
        description="Browse, search, and launch interactive Python OOP exercises from this workspace once the library API is available."
      />
    </div>
  )
}

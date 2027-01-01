import { Boxes } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function PathsPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Learning Paths"
        description="Structured Python OOP tracks covering core concepts through advanced design patterns."
      />
      <EmptyState
        icon={<Boxes className="h-5 w-5" aria-hidden="true" />}
        title="No learning paths loaded yet"
        description="Topic tracks and progressive exercise modules will be populated here when the exercise library is wired up."
      />
    </div>
  )
}

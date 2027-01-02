import { Badge, Card } from '../../../components/common'
import type { DifficultyLevel, DifficultyProgress } from '../../../types/dashboard'
import { ProgressBar } from './ProgressBar'
import type { ProgressTone } from './ProgressBar'

const difficultyMeta: Record<DifficultyLevel, { label: string; tone: ProgressTone }> = {
  beginner: { label: 'Beginner', tone: 'accent' },
  intermediate: { label: 'Intermediate', tone: 'warning' },
  advanced: { label: 'Advanced', tone: 'danger' },
}

export interface DifficultyBreakdownCardProps {
  items: DifficultyProgress[]
}

export function DifficultyBreakdownCard({ items }: DifficultyBreakdownCardProps) {
  return (
    <Card className="space-y-5 p-6">
      <div className="space-y-1">
        <h2 className="text-base font-semibold text-ink">By difficulty</h2>
        <p className="text-xs text-ink-secondary">
          Progressive problem breakdown across all topics.
        </p>
      </div>

      <div className="space-y-4">
        {items.map((item) => {
          const meta = difficultyMeta[item.difficulty]
          return (
            <div key={item.difficulty} className="space-y-2">
              <div className="flex items-center justify-between">
                <Badge variant={item.difficulty}>{meta.label}</Badge>
                <span className="font-mono text-xs text-ink-secondary">
                  <span className="font-medium text-ink">{item.solved}</span> / {item.total}
                </span>
              </div>
              <ProgressBar
                value={item.solved}
                max={item.total}
                tone={meta.tone}
                label={`${meta.label} problems solved`}
              />
            </div>
          )
        })}
      </div>
    </Card>
  )
}

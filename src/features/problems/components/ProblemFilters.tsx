import { Search, X } from 'lucide-react'
import { Button, Input } from '../../../components/common'
import { cn } from '../../../lib/cn'
import type { DifficultyLevel } from '../../../types/dashboard'
import type { TopicSummary } from '../../../types/problem'

const DIFFICULTY_OPTIONS: Array<{ value: DifficultyLevel | 'all'; label: string }> = [
  { value: 'all', label: 'All' },
  { value: 'beginner', label: 'Beginner' },
  { value: 'intermediate', label: 'Intermediate' },
  { value: 'advanced', label: 'Advanced' },
]

export interface ProblemFiltersProps {
  search: string
  topic: string
  difficulty: DifficultyLevel | 'all'
  topics: TopicSummary[]
  onSearchChange: (value: string) => void
  onTopicChange: (value: string) => void
  onDifficultyChange: (value: DifficultyLevel | 'all') => void
  onReset: () => void
}

export function ProblemFilters({
  search,
  topic,
  difficulty,
  topics,
  onSearchChange,
  onTopicChange,
  onDifficultyChange,
  onReset,
}: ProblemFiltersProps) {
  const hasFilters = Boolean(search.trim() || topic || difficulty !== 'all')

  return (
    <div className="space-y-4 rounded-xl border border-line bg-surface p-4">
      <div className="grid gap-3 md:grid-cols-12">
        <div className="md:col-span-6">
          <Input
            type="search"
            value={search}
            onChange={(event) => onSearchChange(event.target.value)}
            placeholder="Search by title, concept, or topic..."
            leadingIcon={<Search className="h-4 w-4" />}
            aria-label="Search problems"
          />
        </div>
        <div className="md:col-span-4">
          <select
            value={topic}
            onChange={(event) => onTopicChange(event.target.value)}
            aria-label="Filter by topic"
            className="h-10 w-full rounded-lg border border-line bg-elevated px-3 text-sm text-ink transition-colors hover:border-line-strong focus:border-accent"
          >
            <option value="">All topics</option>
            {topics.map((item) => (
              <option key={item.slug} value={item.slug}>
                {String(item.order).padStart(2, '0')}. {item.title}
              </option>
            ))}
          </select>
        </div>
        <div className="flex items-center md:col-span-2 md:justify-end">
          {hasFilters ? (
            <Button variant="ghost" size="sm" onClick={onReset} className="h-10 w-full md:w-auto">
              <X className="h-4 w-4" aria-hidden="true" />
              Clear
            </Button>
          ) : null}
        </div>
      </div>

      <div className="flex flex-wrap items-center gap-2" role="group" aria-label="Filter by difficulty">
        {DIFFICULTY_OPTIONS.map((option) => {
          const isSelected = difficulty === option.value
          return (
            <button
              key={option.value}
              type="button"
              onClick={() => onDifficultyChange(option.value)}
              className={cn(
                'h-8 rounded-md border px-3 text-xs font-medium transition-colors cursor-pointer',
                isSelected
                  ? 'border-accent/40 bg-accent-soft text-accent'
                  : 'border-line bg-elevated text-ink-secondary hover:border-line-strong hover:text-ink',
              )}
            >
              {option.label}
            </button>
          )
        })}
      </div>
    </div>
  )
}

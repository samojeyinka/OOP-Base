import { ChevronDown, Lightbulb } from 'lucide-react'
import { useState } from 'react'
import { cn } from '../../../lib/cn'

export interface HintsPanelProps {
  hints: string[]
}

export function HintsPanel({ hints }: HintsPanelProps) {
  const [openIndices, setOpenIndices] = useState<number[]>([])

  function toggleHint(index: number) {
    setOpenIndices((current) =>
      current.includes(index) ? current.filter((item) => item !== index) : [...current, index],
    )
  }

  return (
    <div className="space-y-2.5">
      {hints.map((hint, index) => {
        const isOpen = openIndices.includes(index)
        return (
          <div key={`${index}-${hint}`} className="overflow-hidden rounded-xl border border-line bg-surface">
            <button
              type="button"
              onClick={() => toggleHint(index)}
              aria-expanded={isOpen}
              className="flex w-full items-center justify-between px-4 py-3 text-left text-sm font-medium text-ink transition-colors hover:bg-elevated cursor-pointer"
            >
              <span className="inline-flex items-center gap-2">
                <Lightbulb className="h-4 w-4 text-warning" aria-hidden="true" />
                Hint {index + 1}
              </span>
              <ChevronDown
                className={cn(
                  'h-4 w-4 text-ink-muted transition-transform',
                  isOpen && 'rotate-180',
                )}
                aria-hidden="true"
              />
            </button>
            {isOpen ? (
              <div className="border-t border-line bg-elevated px-4 py-3 text-sm leading-relaxed text-ink-secondary">
                {hint}
              </div>
            ) : null}
          </div>
        )
      })}
    </div>
  )
}

import { FileCode2, Play, RotateCcw, Send } from 'lucide-react'
import { Badge, Button } from '../../../components/common'

export interface EditorToolbarProps {
  filename?: string
  isModified: boolean
  isSubmitting: boolean
  onReset: () => void
  onRun: () => void
  onSubmit: () => void
}

export function EditorToolbar({
  filename = 'solution.py',
  isModified,
  isSubmitting,
  onReset,
  onRun,
  onSubmit,
}: EditorToolbarProps) {
  return (
    <div className="flex flex-wrap items-center justify-between gap-2 border-b border-line bg-elevated px-4 py-2.5">
      <div className="flex items-center gap-2.5">
        <span className="inline-flex items-center gap-1.5 font-mono text-xs font-medium text-ink">
          <FileCode2 className="h-4 w-4 text-accent" aria-hidden="true" />
          {filename}
        </span>
        <Badge variant="info">Python 3.13</Badge>
        {isModified ? (
          <span className="rounded bg-warning-soft px-1.5 py-0.5 font-mono text-[10px] font-medium text-warning">
            Modified
          </span>
        ) : null}
      </div>

      <div className="flex items-center gap-2">
        <Button
          variant="ghost"
          size="sm"
          onClick={onReset}
          disabled={!isModified || isSubmitting}
          aria-label="Reset code to starter template"
        >
          <RotateCcw className="h-3.5 w-3.5" aria-hidden="true" />
          Reset
        </Button>

        <Button
          variant="secondary"
          size="sm"
          onClick={onRun}
          disabled={isSubmitting}
        >
          <Play className="h-3.5 w-3.5" aria-hidden="true" />
          Run
        </Button>

        <Button
          variant="primary"
          size="sm"
          onClick={onSubmit}
          isLoading={isSubmitting}
        >
          <Send className="h-3.5 w-3.5" aria-hidden="true" />
          Submit
        </Button>
      </div>
    </div>
  )
}

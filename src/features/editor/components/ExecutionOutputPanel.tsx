import { AlertTriangle, CheckCircle2, Info, Loader2, TerminalSquare } from 'lucide-react'
import { Badge } from '../../../components/common'
import type { BadgeVariant } from '../../../components/common'

export type WorkspaceOutputState =
  | { kind: 'idle' }
  | { kind: 'loading'; label: string }
  | { kind: 'info'; title: string; message: string }
  | { kind: 'error'; title: string; message: string }
  | { kind: 'result'; status: string; variant: BadgeVariant; summary: string; details?: string }

export interface ExecutionOutputPanelProps {
  output: WorkspaceOutputState
}

export function ExecutionOutputPanel({ output }: ExecutionOutputPanelProps) {
  return (
    <div className="border-t border-line bg-surface">
      <div className="flex items-center gap-2 border-b border-line bg-elevated px-4 py-2">
        <TerminalSquare className="h-3.5 w-3.5 text-ink-muted" aria-hidden="true" />
        <span className="font-mono text-xs font-medium text-ink-secondary">Console</span>
      </div>

      <div className="min-h-[96px] p-4">
        {output.kind === 'idle' ? (
          <p className="text-xs leading-relaxed text-ink-muted">
            Edit your implementation in the editor above. Drafts are saved automatically in your
            browser.
          </p>
        ) : null}

        {output.kind === 'loading' ? (
          <div role="status" className="flex items-center gap-2.5 text-xs text-ink-secondary">
            <Loader2 className="h-4 w-4 animate-spin text-accent" aria-hidden="true" />
            <span>{output.label}</span>
          </div>
        ) : null}

        {output.kind === 'info' ? (
          <div className="flex items-start gap-2.5 rounded-lg border border-info/25 bg-info-soft p-3 text-xs">
            <Info className="mt-0.5 h-4 w-4 shrink-0 text-info" aria-hidden="true" />
            <div className="space-y-0.5">
              <p className="font-semibold text-ink">{output.title}</p>
              <p className="leading-relaxed text-ink-secondary">{output.message}</p>
            </div>
          </div>
        ) : null}

        {output.kind === 'error' ? (
          <div
            role="alert"
            className="flex items-start gap-2.5 rounded-lg border border-danger/30 bg-danger-soft p-3 text-xs"
          >
            <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-danger" aria-hidden="true" />
            <div className="space-y-0.5">
              <p className="font-semibold text-ink">{output.title}</p>
              <p className="leading-relaxed text-ink-secondary">{output.message}</p>
            </div>
          </div>
        ) : null}

        {output.kind === 'result' ? (
          <div className="space-y-2.5">
            <div className="flex items-center gap-2">
              <CheckCircle2 className="h-4 w-4 text-accent" aria-hidden="true" />
              <Badge variant={output.variant}>{output.status}</Badge>
            </div>
            <p className="text-xs text-ink-secondary">{output.summary}</p>
            {output.details ? (
              <pre className="overflow-x-auto rounded-lg border border-line bg-canvas p-3 font-mono text-xs text-ink">
                <code>{output.details}</code>
              </pre>
            ) : null}
          </div>
        ) : null}
      </div>
    </div>
  )
}

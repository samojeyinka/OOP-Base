import { Check, Copy, FileCode2 } from 'lucide-react'
import { useState } from 'react'

export interface StarterCodePreviewProps {
  code: string
  filename?: string
}

export function StarterCodePreview({ code, filename = 'solution.py' }: StarterCodePreviewProps) {
  const [copied, setCopied] = useState(false)

  async function handleCopy() {
    try {
      await navigator.clipboard.writeText(code)
      setCopied(true)
      window.setTimeout(() => setCopied(false), 1800)
    } catch {
      setCopied(false)
    }
  }

  return (
    <div className="overflow-hidden rounded-xl border border-line bg-surface">
      <div className="flex items-center justify-between border-b border-line bg-elevated px-4 py-2.5">
        <span className="inline-flex items-center gap-2 font-mono text-xs text-ink-secondary">
          <FileCode2 className="h-4 w-4 text-accent" aria-hidden="true" />
          {filename}
        </span>
        <button
          type="button"
          onClick={() => {
            void handleCopy()
          }}
          className="inline-flex h-7 items-center gap-1.5 rounded-md border border-line bg-surface px-2.5 text-xs font-medium text-ink-secondary transition-colors hover:border-line-strong hover:text-ink cursor-pointer"
          aria-label="Copy starter code"
        >
          {copied ? (
            <>
              <Check className="h-3.5 w-3.5 text-success" aria-hidden="true" />
              Copied
            </>
          ) : (
            <>
              <Copy className="h-3.5 w-3.5" aria-hidden="true" />
              Copy
            </>
          )}
        </button>
      </div>

      <pre className="overflow-x-auto bg-canvas p-4 font-mono text-[13px] leading-relaxed text-ink">
        <code>{code}</code>
      </pre>
    </div>
  )
}

import { Card } from '../../../components/common'
import type { ProblemExample } from '../../../types/problem'

export interface ExamplesListProps {
  examples: ProblemExample[]
}

export function ExamplesList({ examples }: ExamplesListProps) {
  return (
    <div className="space-y-3">
      {examples.map((example, index) => (
        <Card key={`${index}-${example.input}`} className="space-y-3 bg-elevated p-4">
          <p className="font-mono text-xs font-medium uppercase tracking-wider text-ink-muted">
            Example {index + 1}
          </p>

          <div className="space-y-2">
            <div>
              <p className="text-xs font-medium text-ink-secondary">Input</p>
              <pre className="mt-1 overflow-x-auto rounded-lg border border-line bg-canvas px-3 py-2 font-mono text-xs text-ink">
                <code>{example.input}</code>
              </pre>
            </div>
            <div>
              <p className="text-xs font-medium text-ink-secondary">Output</p>
              <pre className="mt-1 overflow-x-auto rounded-lg border border-line bg-canvas px-3 py-2 font-mono text-xs text-accent">
                <code>{example.output}</code>
              </pre>
            </div>
          </div>

          <p className="text-xs leading-relaxed text-ink-secondary">{example.explanation}</p>
        </Card>
      ))}
    </div>
  )
}

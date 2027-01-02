import { useEffect, useState } from 'react'
import { clearCodeDraft, getCodeDraft, saveCodeDraft } from '../codeDraftStorage'
import { EditorToolbar } from './EditorToolbar'
import { ExecutionOutputPanel } from './ExecutionOutputPanel'
import type { WorkspaceOutputState } from './ExecutionOutputPanel'
import { PythonCodeEditor } from './PythonCodeEditor'

export interface CodeWorkspaceProps {
  problemSlug: string
  starterCode: string
}

export function CodeWorkspace({ problemSlug, starterCode }: CodeWorkspaceProps) {
  const [code, setCode] = useState<string>(() => getCodeDraft(problemSlug) ?? starterCode)
  const [output, setOutput] = useState<WorkspaceOutputState>({ kind: 'idle' })

  useEffect(() => {
    setCode(getCodeDraft(problemSlug) ?? starterCode)
    setOutput({ kind: 'idle' })
  }, [problemSlug, starterCode])

  const isModified = code !== starterCode

  function handleCodeChange(nextCode: string) {
    setCode(nextCode)
    if (nextCode === starterCode) {
      clearCodeDraft(problemSlug)
    } else {
      saveCodeDraft(problemSlug, nextCode)
    }
  }

  function handleReset() {
    clearCodeDraft(problemSlug)
    setCode(starterCode)
    setOutput({
      kind: 'info',
      title: 'Starter code restored',
      message: 'Your editor has been reset to the original template for this problem.',
    })
  }

  function handleRun() {
    setOutput({
      kind: 'info',
      title: 'Execution engine not connected yet',
      message:
        'For security, Python code is never executed in the browser or API server. Isolated execution will be connected in the submission engine phase.',
    })
  }

  function handleSubmit() {
    if (!code.trim()) {
      setOutput({
        kind: 'error',
        title: 'Cannot submit empty code',
        message: 'Write your Python implementation before submitting.',
      })
      return
    }

    setOutput({
      kind: 'info',
      title: 'Submission API not connected yet',
      message:
        'Your draft is saved locally in this browser. Submissions and automated grading will be enabled once the submission API and isolated runner are wired up.',
    })
  }

  return (
    <div className="overflow-hidden rounded-xl border border-line bg-surface">
      <EditorToolbar
        isModified={isModified}
        isSubmitting={output.kind === 'loading'}
        onReset={handleReset}
        onRun={handleRun}
        onSubmit={handleSubmit}
      />
      <PythonCodeEditor value={code} onChange={handleCodeChange} />
      <ExecutionOutputPanel output={output} />
    </div>
  )
}

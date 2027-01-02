import { useEffect, useState } from 'react'
import { ApiClientError } from '../../../lib/apiError'
import type { BadgeVariant } from '../../../components/common'
import { useAuth } from '../../auth/useAuth'
import { SubmissionHistoryList } from '../../submissions/components/SubmissionHistoryList'
import { useCreateSubmission, useSubmissions } from '../../submissions/useSubmissions'
import type { SubmissionStatus } from '../../../types/submission'
import { clearCodeDraft, getCodeDraft, saveCodeDraft } from '../codeDraftStorage'
import { EditorToolbar } from './EditorToolbar'
import { ExecutionOutputPanel } from './ExecutionOutputPanel'
import type { WorkspaceOutputState } from './ExecutionOutputPanel'
import { PythonCodeEditor } from './PythonCodeEditor'

const STATUS_BADGE_VARIANTS: Record<SubmissionStatus, BadgeVariant> = {
  Pending: 'info',
  Accepted: 'success',
  'Wrong Answer': 'error',
  'Syntax Error': 'error',
  'Runtime Error': 'warning',
  'Time Limit Exceeded': 'warning',
}

export interface CodeWorkspaceProps {
  problemSlug: string
  starterCode: string
}

export function CodeWorkspace({ problemSlug, starterCode }: CodeWorkspaceProps) {
  const { isAuthenticated } = useAuth()
  const [code, setCode] = useState<string>(() => getCodeDraft(problemSlug) ?? starterCode)
  const [output, setOutput] = useState<WorkspaceOutputState>({ kind: 'idle' })

  const createSubmissionMutation = useCreateSubmission()
  const { data: historyData } = useSubmissions(problemSlug, isAuthenticated)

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
        'For security, Python code is never executed in the browser or API server. Isolated execution will be connected in the execution engine phase.',
    })
  }

  async function handleSubmit() {
    if (!code.trim()) {
      setOutput({
        kind: 'error',
        title: 'Cannot submit empty code',
        message: 'Write your Python implementation before submitting.',
      })
      return
    }

    if (!isAuthenticated) {
      setOutput({
        kind: 'info',
        title: 'Sign in required',
        message: 'Please sign in or create an account to save and submit your solution.',
      })
      return
    }

    setOutput({ kind: 'loading', label: 'Saving submission...' })

    try {
      const submission = await createSubmissionMutation.mutateAsync({
        problem_slug: problemSlug,
        code,
      })

      setOutput({
        kind: 'result',
        status: submission.status,
        variant: STATUS_BADGE_VARIANTS[submission.status],
        summary: submission.summary,
        details: submission.error_message ?? undefined,
      })
    } catch (error) {
      const message =
        error instanceof ApiClientError
          ? error.message
          : 'Unable to submit your solution right now. Please try again.'
      setOutput({
        kind: 'error',
        title: 'Submission failed',
        message,
      })
    }
  }

  return (
    <div className="space-y-4">
      <div className="overflow-hidden rounded-xl border border-line bg-surface">
        <EditorToolbar
          isModified={isModified}
          isSubmitting={createSubmissionMutation.isPending}
          onReset={handleReset}
          onRun={handleRun}
          onSubmit={() => {
            void handleSubmit()
          }}
        />
        <PythonCodeEditor value={code} onChange={handleCodeChange} />
        <ExecutionOutputPanel output={output} />
      </div>

      {isAuthenticated && historyData ? (
        <SubmissionHistoryList items={historyData.items} />
      ) : null}
    </div>
  )
}

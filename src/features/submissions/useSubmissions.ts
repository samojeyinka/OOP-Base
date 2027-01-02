import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import type { CreateSubmissionPayload } from '../../types/submission'
import { createSubmission, fetchSubmissions } from './submissionsApi'

export function useSubmissions(problemSlug?: string, enabled = true) {
  return useQuery({
    queryKey: ['submissions', problemSlug ?? 'all'],
    queryFn: () =>
      fetchSubmissions({
        problem_slug: problemSlug,
        page: 1,
        page_size: 20,
      }),
    enabled,
  })
}

export function useCreateSubmission() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (payload: CreateSubmissionPayload) => createSubmission(payload),
    onSuccess: (submission) => {
      void queryClient.invalidateQueries({ queryKey: ['submissions'] })
      void queryClient.invalidateQueries({
        queryKey: ['submissions', submission.problem_slug],
      })
      void queryClient.invalidateQueries({ queryKey: ['dashboard', 'summary'] })
    },
  })
}

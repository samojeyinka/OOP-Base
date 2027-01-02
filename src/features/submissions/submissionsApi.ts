import { apiClient } from '../../lib/apiClient'
import type {
  CreateSubmissionPayload,
  SubmissionListResponse,
  SubmissionRecord,
} from '../../types/submission'

export async function createSubmission(
  payload: CreateSubmissionPayload,
): Promise<SubmissionRecord> {
  const response = await apiClient.post<SubmissionRecord>('/submissions', payload)
  return response.data
}

export async function fetchSubmissions(params?: {
  problem_slug?: string
  page?: number
  page_size?: number
}): Promise<SubmissionListResponse> {
  const response = await apiClient.get<SubmissionListResponse>('/submissions', { params })
  return response.data
}

export async function fetchSubmissionById(submissionId: string): Promise<SubmissionRecord> {
  const response = await apiClient.get<SubmissionRecord>(
    `/submissions/${encodeURIComponent(submissionId)}`,
  )
  return response.data
}

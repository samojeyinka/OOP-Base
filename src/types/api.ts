export interface ApiErrorPayload {
  detail?: string
  message?: string
  code?: string
}

export interface ApiResponse<TData> {
  data: TData
  message?: string
}

export interface PaginatedResponse<TItem> {
  items: TItem[]
  total: number
  page: number
  page_size: number
}

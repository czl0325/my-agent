import { post } from '../http.ts'
import type { IChatInfo } from '../../model/app.ts'

export const debugApp = (appId: string, query: string) => {
  return post<IChatInfo>(`/apps/${appId}/debug`, { body: { query } })
}

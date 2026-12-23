import { API_URL } from '../config.ts'

export type BaseResponse<T> = {
  code: string
  message: string
  data: T
}

export type BasePaginatorResponse<T> = BaseResponse<{
  list: T[]
  paginator: {
    total_page: number
    total_record: number
    current_page: number
    page_size: number
  }
}>

export const HttpCode = {
  success: 'success',
  fail: 'fail',
  notFound: 'not_found',
  unauthorized: 'unauthorized',
  forbidden: 'forbidden',
}

export type HttpCode = {
  success: 'success'
  fail: 'fail'
}
const TIMEOUT = 60
export type Http = {}
const baseFetchOptions = {
  method: 'GET',
  mode: 'cors',
  credentials: 'include',
  headers: new Headers({
    'Content-Type': 'application/json',
  }),
  redirect: 'follow',
}

type FetchOptionType = Omit<RequestInit, 'body'> & {
  params?: Record<string, any>
  body?: BodyInit | Record<string, any> | null
}

const baseFetch = <T>(url: string, fetchOption: FetchOptionType): Promise<T> => {
  const options: typeof baseFetchOptions & FetchOptionType = Object.assign(
    {},
    baseFetchOptions,
    fetchOption,
  )
  let fullUrl = `${API_URL}${url.startsWith('/') ? url : `/${url}`}`
  const { method, params, body } = options
  if (method === 'GET' && params) {
    const paramArray: string[] = []
    Object.keys(params).forEach((key: string) => {
      paramArray.push(`${key}=${encodeURIComponent(params[key])}`)
    })
    if (fullUrl.search(/\?/) === -1) {
      fullUrl += `?${paramArray.join('&')}`
    } else {
      fullUrl += `&${paramArray.join('&')}`
    }
    delete options.params
  }
  if (body) {
    options.body = JSON.stringify(body)
  }
  return Promise.race([
    new Promise((_, reject) => {
      setTimeout(() => {
        reject(new Error('接口请求超时'))
      }, TIMEOUT * 1000)
    }),
    new Promise((resolve, reject) => {
      globalThis.fetch(fullUrl, options as RequestInit).then(
        async (res) => {
          const resp: BaseResponse<T> = await res.json()
          if (resp.code === HttpCode.success) {
            resolve(resp.data as T)
          } else {
            reject(new Error(resp.message))
          }
        },
        (err) => reject(err),
      )
    }),
  ]) as Promise<T>
}

export const request = <T>(url: string, option: FetchOptionType) => {
  return baseFetch<T>(url, option)
}

export const get = <T>(url: string, option: FetchOptionType) => {
  return request<T>(url, option)
}

export const post = <T>(url: string, option: FetchOptionType) => {
  return request<T>(url, Object.assign({}, option, { method: 'POST' }))
}

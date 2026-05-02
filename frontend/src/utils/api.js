import axios from 'axios'
import router from '@/router'
import { useAuthStore } from '@/stores/auth'
import { useAppStore } from '@/stores/app'

let pendingRequests = 0

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

function showGlobalLoading() {
  pendingRequests++
  const appStore = useAppStore()
  if (pendingRequests === 1) {
    appStore.showGlobalLoading()
  }
}

function hideGlobalLoading() {
  pendingRequests--
  const appStore = useAppStore()
  if (pendingRequests <= 0) {
    pendingRequests = 0
    appStore.hideGlobalLoading()
  }
}

function handleError(error, showMessage = true) {
  const appStore = useAppStore()
  const authStore = useAuthStore()
  
  let message = '网络请求失败'
  
  if (error.response) {
    const { status, data } = error.response
    
    switch (status) {
      case 400:
        message = data?.message || '请求参数错误'
        break
      case 401:
        message = data?.message || '登录已过期，请重新登录'
        authStore.logout()
        router.push('/login')
        break
      case 403:
        message = data?.message || '无权限访问此资源'
        break
      case 404:
        message = data?.message || '请求的资源不存在'
        break
      case 409:
        message = data?.message || '资源冲突'
        break
      case 422:
        message = data?.message || '数据验证失败'
        break
      case 500:
        message = '服务器内部错误，请稍后重试'
        break
      case 502:
      case 503:
      case 504:
        message = '服务器暂时不可用，请稍后重试'
        break
      default:
        message = data?.message || `请求失败 (${status})`
    }
  } else if (error.code === 'ECONNABORTED') {
    message = '请求超时，请稍后重试'
  } else if (error.message.includes('Network Error')) {
    message = '网络连接失败，请检查网络'
  } else {
    message = error.message || '未知错误'
  }
  
  if (showMessage && message) {
    appStore.showError(message)
  }
  
  return Promise.reject({
    ...error,
    message
  })
}

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    
    if (config.showLoading !== false) {
      showGlobalLoading()
    }
    
    return config
  },
  (error) => {
    hideGlobalLoading()
    return Promise.reject(error)
  }
)

api.interceptors.response.use(
  (response) => {
    if (response.config.showLoading !== false) {
      hideGlobalLoading()
    }
    
    const { data } = response
    
    if (data.code && data.code !== 200 && data.code !== 201) {
      const appStore = useAppStore()
      if (data.message) {
        appStore.showError(data.message)
      }
      return Promise.reject({
        response,
        message: data.message,
        data: data
      })
    }
    
    return response
  },
  (error) => {
    if (error.config?.showLoading !== false) {
      hideGlobalLoading()
    }
    
    return handleError(error, error.config?.showError !== false)
  }
)

api.getList = async (url, params = {}, options = {}) => {
  const response = await api.get(url, {
    params: {
      page: 1,
      per_page: 10,
      ...params
    },
    ...options
  })
  return response.data
}

api.getDetail = async (url, id, options = {}) => {
  const response = await api.get(`${url}/${id}`, options)
  return response.data
}

api.postData = async (url, data = {}, options = {}) => {
  const response = await api.post(url, data, options)
  return response.data
}

api.putData = async (url, id, data = {}, options = {}) => {
  const response = await api.put(`${url}/${id}`, data, options)
  return response.data
}

api.deleteData = async (url, id, options = {}) => {
  const response = await api.delete(`${url}/${id}`, options)
  return response.data
}

export default api

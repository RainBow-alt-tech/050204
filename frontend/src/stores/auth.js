import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/utils/api'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token'))
  const refreshToken = ref(localStorage.getItem('refresh_token'))
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))
  const permissions = ref(JSON.parse(localStorage.getItem('permissions') || '[]'))

  const isAuthenticated = computed(() => !!token.value)
  const isAdmin = computed(() => user.value?.role_name === '系统管理员' || user.value?.role_name === 'admin')
  const roleName = computed(() => user.value?.role_name || '')

  async function login(username, password) {
    try {
      const response = await api.post('/auth/login', { username, password })
      const data = response.data.data
      
      token.value = data.access_token
      refreshToken.value = data.refresh_token
      user.value = data.user
      
      localStorage.setItem('token', data.access_token)
      localStorage.setItem('refresh_token', data.refresh_token)
      localStorage.setItem('user', JSON.stringify(data.user))
      
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        message: error.response?.data?.message || '登录失败' 
      }
    }
  }

  function logout() {
    token.value = null
    refreshToken.value = null
    user.value = null
    permissions.value = []
    
    localStorage.removeItem('token')
    localStorage.removeItem('refresh_token')
    localStorage.removeItem('user')
    localStorage.removeItem('permissions')
  }

  function updateUser(userData) {
    user.value = userData
    localStorage.setItem('user', JSON.stringify(userData))
  }

  function hasPermission(permission) {
    if (!permission) return true
    if (isAdmin.value) return true
    
    return permissions.value.includes(permission)
  }

  function setToken(newToken) {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  return {
    token,
    refreshToken,
    user,
    permissions,
    isAuthenticated,
    isAdmin,
    roleName,
    login,
    logout,
    updateUser,
    hasPermission,
    setToken
  }
})

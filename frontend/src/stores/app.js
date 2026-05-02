import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useAppStore = defineStore('app', () => {
  const sidebarOpen = ref(true)
  const loading = ref(false)
  const globalLoading = ref(false)
  const notifications = ref([])
  const theme = ref('light')

  const isLoading = computed(() => loading.value || globalLoading.value)

  function toggleSidebar() {
    sidebarOpen.value = !sidebarOpen.value
  }

  function showLoading() {
    loading.value = true
  }

  function hideLoading() {
    loading.value = false
  }

  function showGlobalLoading() {
    globalLoading.value = true
  }

  function hideGlobalLoading() {
    globalLoading.value = false
  }

  function showToast(message, type = 'info') {
    const id = Date.now()
    const notification = {
      id,
      message,
      type,
      duration: 3000
    }
    notifications.value.push(notification)
    
    setTimeout(() => {
      removeToast(id)
    }, notification.duration)
  }

  function removeToast(id) {
    const index = notifications.value.findIndex(n => n.id === id)
    if (index > -1) {
      notifications.value.splice(index, 1)
    }
  }

  function showSuccess(message) {
    showToast(message, 'success')
  }

  function showError(message) {
    showToast(message, 'error')
  }

  function showWarning(message) {
    showToast(message, 'warning')
  }

  function showInfo(message) {
    showToast(message, 'info')
  }

  return {
    sidebarOpen,
    loading,
    globalLoading,
    notifications,
    theme,
    isLoading,
    toggleSidebar,
    showLoading,
    hideLoading,
    showGlobalLoading,
    hideGlobalLoading,
    showToast,
    showSuccess,
    showError,
    showWarning,
    showInfo,
    removeToast
  }
})

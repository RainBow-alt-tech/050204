import { defineStore } from 'pinia'
import { ref, computed, reactive } from 'vue'

export const useModalStore = defineStore('modal', () => {
  const modals = ref([])
  const confirmModal = ref({
    visible: false,
    title: '',
    message: '',
    confirmText: '确认',
    cancelText: '取消',
    type: 'warning',
    onConfirm: null,
    onCancel: null
  })

  const currentModal = computed(() => modals.value[modals.value.length - 1] || null)

  function openModal(component, props = {}, options = {}) {
    const modalId = Date.now() + Math.random()
    const modal = {
      id: modalId,
      component,
      props,
      options: {
        closable: true,
        backdropClose: true,
        size: 'md',
        ...options
      }
    }
    modals.value.push(modal)
    return modalId
  }

  function closeModal(modalId = null) {
    if (modalId) {
      const index = modals.value.findIndex(m => m.id === modalId)
      if (index > -1) {
        modals.value.splice(index, 1)
      }
    } else {
      modals.value.pop()
    }
  }

  function closeAllModals() {
    modals.value = []
  }

  function showConfirm(options) {
    return new Promise((resolve) => {
      confirmModal.value = {
        visible: true,
        title: options.title || '确认',
        message: options.message || '确定执行此操作吗？',
        confirmText: options.confirmText || '确认',
        cancelText: options.cancelText || '取消',
        type: options.type || 'warning',
        onConfirm: () => {
          confirmModal.value.visible = false
          resolve(true)
        },
        onCancel: () => {
          confirmModal.value.visible = false
          resolve(false)
        }
      }
    })
  }

  function hideConfirm() {
    confirmModal.value.visible = false
    if (confirmModal.value.onCancel) {
      confirmModal.value.onCancel()
    }
  }

  return {
    modals,
    confirmModal,
    currentModal,
    openModal,
    closeModal,
    closeAllModals,
    showConfirm,
    hideConfirm
  }
})

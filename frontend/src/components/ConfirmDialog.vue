<template>
  <Teleport to="body">
    <Transition name="confirm-fade">
      <div 
        v-if="modalStore.confirmModal.visible" 
        class="confirm-backdrop"
        @click="handleBackdropClick"
      >
        <div class="confirm-container" @click.stop>
          <div class="confirm-icon" :class="iconClass">
            <i :class="iconName"></i>
          </div>
          <div class="confirm-content">
            <h5 class="confirm-title">{{ modalStore.confirmModal.title }}</h5>
            <p class="confirm-message">{{ modalStore.confirmModal.message }}</p>
          </div>
          <div class="confirm-footer">
            <button 
              type="button" 
              class="btn btn-secondary"
              @click="handleCancel"
            >
              {{ modalStore.confirmModal.cancelText }}
            </button>
            <button 
              type="button" 
              class="btn"
              :class="confirmBtnClass"
              @click="handleConfirm"
            >
              {{ modalStore.confirmModal.confirmText }}
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { computed } from 'vue'
import { useModalStore } from '@/stores/modal'

const modalStore = useModalStore()

const iconClass = computed(() => {
  const type = modalStore.confirmModal.type
  return {
    'icon-warning': type === 'warning',
    'icon-danger': type === 'danger',
    'icon-info': type === 'info',
    'icon-success': type === 'success'
  }
})

const iconName = computed(() => {
  const type = modalStore.confirmModal.type
  const icons = {
    warning: 'bi bi-exclamation-triangle',
    danger: 'bi bi-x-circle',
    info: 'bi bi-info-circle',
    success: 'bi bi-check-circle'
  }
  return icons[type] || icons.warning
})

const confirmBtnClass = computed(() => {
  const type = modalStore.confirmModal.type
  const classes = {
    warning: 'btn-warning',
    danger: 'btn-danger',
    info: 'btn-primary',
    success: 'btn-success'
  }
  return classes[type] || 'btn-primary'
})

function handleConfirm() {
  if (modalStore.confirmModal.onConfirm) {
    modalStore.confirmModal.onConfirm()
  }
}

function handleCancel() {
  if (modalStore.confirmModal.onCancel) {
    modalStore.confirmModal.onCancel()
  }
}

function handleBackdropClick() {
}
</script>

<style scoped>
.confirm-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 99999;
}

.confirm-container {
  background: #fff;
  border-radius: 12px;
  max-width: 420px;
  width: 100%;
  margin: 16px;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
  overflow: hidden;
}

.confirm-icon {
  text-align: center;
  padding: 32px 32px 16px;
  font-size: 64px;
}

.confirm-icon.icon-warning { color: #ffc107; }
.confirm-icon.icon-danger { color: #dc3545; }
.confirm-icon.icon-info { color: #0d6efd; }
.confirm-icon.icon-success { color: #198754; }

.confirm-content {
  text-align: center;
  padding: 0 32px 24px;
}

.confirm-title {
  font-size: 18px;
  font-weight: 600;
  color: #212529;
  margin: 0 0 8px;
}

.confirm-message {
  font-size: 14px;
  color: #6c757d;
  margin: 0;
  line-height: 1.6;
}

.confirm-footer {
  display: flex;
  gap: 12px;
  padding: 16px 24px 24px;
  justify-content: center;
}

.confirm-footer .btn {
  min-width: 100px;
}

.confirm-fade-enter-active,
.confirm-fade-leave-active {
  transition: all 0.2s ease;
}

.confirm-fade-enter-from,
.confirm-fade-leave-to {
  opacity: 0;
}

.confirm-fade-enter-from .confirm-container,
.confirm-fade-leave-to .confirm-container {
  transform: scale(0.9);
}
</style>

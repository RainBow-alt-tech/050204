<template>
  <Teleport to="body">
    <div class="toast-container">
      <TransitionGroup name="toast-list">
        <div 
          v-for="notification in appStore.notifications" 
          :key="notification.id"
          class="toast-item"
          :class="`toast-${notification.type}`"
        >
          <div class="toast-icon">
            <i :class="getIconClass(notification.type)"></i>
          </div>
          <div class="toast-content">
            <div class="toast-message">{{ notification.message }}</div>
          </div>
          <button 
            type="button" 
            class="toast-close"
            @click="appStore.removeToast(notification.id)"
          >
            <i class="bi bi-x"></i>
          </button>
          <div class="toast-progress" :style="progressStyle(notification)"></div>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>

<script setup>
import { useAppStore } from '@/stores/app'

const appStore = useAppStore()

function getIconClass(type) {
  const icons = {
    success: 'bi bi-check-circle',
    error: 'bi bi-x-circle',
    warning: 'bi bi-exclamation-triangle',
    info: 'bi bi-info-circle'
  }
  return icons[type] || icons.info
}

function progressStyle(notification) {
  return {
    animation: `toast-progress ${notification.duration}ms linear forwards`
  }
}
</script>

<style scoped>
.toast-container {
  position: fixed;
  top: 24px;
  right: 24px;
  z-index: 99999;
  max-width: 400px;
  width: 100%;
}

.toast-item {
  position: relative;
  display: flex;
  align-items: flex-start;
  background: #fff;
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  overflow: hidden;
}

.toast-icon {
  font-size: 20px;
  margin-right: 12px;
  flex-shrink: 0;
}

.toast-success .toast-icon { color: #198754; }
.toast-error .toast-icon { color: #dc3545; }
.toast-warning .toast-icon { color: #ffc107; }
.toast-info .toast-icon { color: #0d6efd; }

.toast-content {
  flex: 1;
  min-width: 0;
}

.toast-message {
  font-size: 14px;
  color: #212529;
  line-height: 1.5;
  word-break: break-word;
}

.toast-close {
  background: none;
  border: none;
  padding: 4px;
  margin-left: 12px;
  cursor: pointer;
  opacity: 0.5;
  transition: opacity 0.2s;
  flex-shrink: 0;
}

.toast-close:hover {
  opacity: 1;
}

.toast-close i {
  font-size: 16px;
  color: #6c757d;
}

.toast-progress {
  position: absolute;
  bottom: 0;
  left: 0;
  height: 3px;
  background: currentColor;
  opacity: 0.3;
}

.toast-success .toast-progress { color: #198754; }
.toast-error .toast-progress { color: #dc3545; }
.toast-warning .toast-progress { color: #ffc107; }
.toast-info .toast-progress { color: #0d6efd; }

.toast-list-enter-active,
.toast-list-leave-active {
  transition: all 0.3s ease;
}

.toast-list-enter-from,
.toast-list-leave-to {
  opacity: 0;
  transform: translateX(100%);
}

@keyframes toast-progress {
  from {
    width: 100%;
  }
  to {
    width: 0%;
  }
}

@media (max-width: 480px) {
  .toast-container {
    left: 16px;
    right: 16px;
    max-width: none;
  }
}
</style>

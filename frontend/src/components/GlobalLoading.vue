<template>
  <Teleport to="body">
    <Transition name="loading-fade">
      <div v-if="appStore.globalLoading" class="global-loading">
        <div class="loading-spinner">
        <div class="spinner-border text-primary" style="width: 3rem; height: 3rem;"></div>
        </div>
        <div class="loading-text">加载中...</div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { useAppStore } from '@/stores/app'

const appStore = useAppStore()
</script>

<style scoped>
.global-loading {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(255, 255, 255, 0.85);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 99998;
}

.loading-spinner {
  margin-bottom: 16px;
}

.loading-text {
  font-size: 14px;
  color: #495057;
}

.loading-fade-enter-active,
.loading-fade-leave-active {
  transition: opacity 0.2s ease;
}

.loading-fade-enter-from,
.loading-fade-leave-to {
  opacity: 0;
}
</style>

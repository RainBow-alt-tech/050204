<template>
  <Teleport to="body">
    <Transition name="modal-fade">
      <div 
        v-if="visible" 
        class="modal-backdrop"
        @click="handleBackdropClick"
      >
        <div 
          class="modal-container"
          :class="[`modal-${size}`]"
          @click.stop
        >
          <div class="modal-header">
            <h5 class="modal-title">{{ title }}</h5>
            <button 
              v-if="closable" 
              type="button" 
              class="btn-close"
              @click="handleClose"
            ></button>
          </div>
          <div class="modal-body" :class="{ 'no-padding': noPadding }">
            <slot></slot>
          </div>
          <div v-if="showFooter" class="modal-footer">
            <slot name="footer">
              <button 
                v-if="showCancel" 
                type="button" 
                class="btn btn-secondary"
                @click="handleClose"
              >
                {{ cancelText }}
              </button>
              <button 
                type="button" 
                class="btn"
                :class="confirmClass"
                :disabled="confirmLoading"
                @click="handleConfirm"
              >
                <span v-if="confirmLoading" class="spinner-border spinner-border-sm me-2"></span>
                {{ confirmText }}
              </button>
            </slot>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  title: {
    type: String,
    default: ''
  },
  size: {
    type: String,
    default: 'md',
    validator: (val) => ['sm', 'md', 'lg', 'xl', 'full'].includes(val)
  },
  closable: {
    type: Boolean,
    default: true
  },
  backdropClose: {
    type: Boolean,
    default: true
  },
  showFooter: {
    type: Boolean,
    default: true
  },
  showCancel: {
    type: Boolean,
    default: true
  },
  cancelText: {
    type: String,
    default: '取消'
  },
  confirmText: {
    type: String,
    default: '确认'
  },
  confirmClass: {
    type: String,
    default: 'btn-primary'
  },
  confirmLoading: {
    type: Boolean,
    default: false
  },
  noPadding: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['update:visible', 'close', 'confirm'])

function handleClose() {
  emit('update:visible', false)
  emit('close')
}

function handleConfirm() {
  emit('confirm')
}

function handleBackdropClick() {
  if (props.backdropClose && props.closable) {
    handleClose()
  }
}
</script>

<style scoped>
.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  padding: 16px;
}

.modal-container {
  background: #fff;
  border-radius: 8px;
  max-height: calc(100vh - 32px);
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}

.modal-sm { max-width: 400px; width: 100%; }
.modal-md { max-width: 500px; width: 100%; }
.modal-lg { max-width: 800px; width: 100%; }
.modal-xl { max-width: 1140px; width: 100%; }
.modal-full { width: 100%; max-width: 100%; height: calc(100vh - 32px); }

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-bottom: 1px solid #e9ecef;
  flex-shrink: 0;
}

.modal-title {
  margin: 0;
  font-size: 18px;
  font-weight: 600;
  color: #212529;
}

.modal-body {
  padding: 20px;
  overflow-y: auto;
  flex: 1;
}

.modal-body.no-padding {
  padding: 0;
}

.modal-footer {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding: 16px 20px;
  border-top: 1px solid #e9ecef;
  gap: 12px;
  flex-shrink: 0;
}

.modal-fade-enter-active,
.modal-fade-leave-active {
  transition: all 0.2s ease;
}

.modal-fade-enter-from,
.modal-fade-leave-to {
  opacity: 0;
}

.modal-fade-enter-from .modal-container,
.modal-fade-leave-to .modal-container {
  transform: scale(0.95);
}
</style>

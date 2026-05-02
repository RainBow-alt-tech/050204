<template>
  <div class="empty-state" :class="classList">
    <div class="empty-icon">
      <i :class="iconClass"></i>
    </div>
    <h4 class="empty-title">{{ title }}</h4>
    <p class="empty-description">{{ description }}</p>
    <div v-if="$slots.action" class="empty-action">
      <slot name="action"></slot>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  type: {
    type: String,
    default: 'empty',
    validator: (val) => ['empty', 'search', 'error', 'network', 'permission'].includes(val)
  },
  title: {
    type: String,
    default: ''
  },
  description: {
    type: String,
    default: ''
  }
})

const defaultTitle = computed(() => {
  const titles = {
    empty: '暂无数据',
    search: '未找到相关结果',
    error: '加载失败',
    network: '网络连接失败',
    permission: '无权限访问'
  }
  return titles[props.type] || '暂无数据'
})

const defaultDescription = computed(() => {
  const descriptions = {
    empty: '这里还没有任何内容',
    search: '请尝试使用其他关键词搜索',
    error: '请稍后重试',
    network: '请检查您的网络连接',
    permission: '请联系管理员获取权限'
  }
  return descriptions[props.type] || '这里还没有任何内容'
})

const iconClass = computed(() => {
  const icons = {
    empty: 'bi bi-inbox',
    search: 'bi bi-search',
    error: 'bi bi-exclamation-circle',
    network: 'bi bi-wifi-off',
    permission: 'bi bi-lock'
  }
  return icons[props.type] || icons.empty
})

const classList = computed(() => [
  `empty-${props.type}`
])
</script>

<style scoped>
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 48px 24px;
  text-align: center;
}

.empty-icon {
  font-size: 72px;
  line-height: 1;
  margin-bottom: 16px;
  opacity: 0.5;
}

.empty-search .empty-icon { color: #6c757d; }
.empty-error .empty-icon { color: #dc3545; }
.empty-network .empty-icon { color: #ffc107; }
.empty-permission .empty-icon { color: #6c757d; }

.empty-title {
  font-size: 18px;
  font-weight: 600;
  color: #212529;
  margin: 0 0 8px;
}

.empty-description {
  font-size: 14px;
  color: #6c757d;
  margin: 0 0 24px;
  max-width: 320px;
}

.empty-action {
  display: flex;
  gap: 12px;
}

@media (min-width: 768px) {
  .empty-state {
    padding: 80px 24px;
  }
  
  .empty-icon {
    font-size: 96px;
  }
  
  .empty-title {
    font-size: 20px;
  }
}
</style>

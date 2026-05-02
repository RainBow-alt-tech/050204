<template>
  <div v-if="total > 0" class="pagination-wrapper">
    <div class="pagination-info">
      共 {{ total }} 条记录，第 {{ currentPage }} / {{ totalPages }} 页
    </div>
    <nav>
      <ul class="pagination mb-0">
        <li class="page-item" :class="{ disabled: currentPage <= 1 }">
          <button class="page-link" @click="goPage(1)" :disabled="currentPage <= 1">
            <i class="bi bi-chevron-double-left"></i>
          </button>
        </li>
        <li class="page-item" :class="{ disabled: currentPage <= 1 }">
          <button class="page-link" @click="goPage(currentPage - 1)" :disabled="currentPage <= 1">
            <i class="bi bi-chevron-left"></i>
          </button>
        </li>
        
        <template v-for="page in visiblePages" :key="page">
          <li v-if="page === '...'" class="page-item disabled">
            <span class="page-link">...</span>
          </li>
          <li v-else class="page-item" :class="{ active: page === currentPage }">
            <button class="page-link" @click="goPage(page)">{{ page }}</button>
          </li>
        </template>
        
        <li class="page-item" :class="{ disabled: currentPage >= totalPages }">
          <button class="page-link" @click="goPage(currentPage + 1)" :disabled="currentPage >= totalPages">
            <i class="bi bi-chevron-right"></i>
          </button>
        </li>
        <li class="page-item" :class="{ disabled: currentPage >= totalPages }">
          <button class="page-link" @click="goPage(totalPages)" :disabled="currentPage >= totalPages">
            <i class="bi bi-chevron-double-right"></i>
          </button>
        </li>
      </ul>
    </nav>
    <div class="page-size-selector">
      每页显示:
      <select class="form-select form-select-sm" v-model="localPageSize" @change="handlePageSizeChange">
        <option :value="10">10条</option>
        <option :value="20">20条</option>
        <option :value="50">50条</option>
        <option :value="100">100条</option>
      </select>
    </div>
  </div>
</template>

<script setup>
import { computed, watch, ref } from 'vue'

const props = defineProps({
  total: {
    type: Number,
    default: 0
  },
  currentPage: {
    type: Number,
    default: 1
  },
  pageSize: {
    type: Number,
    default: 10
  },
  maxVisiblePages: {
    type: Number,
    default: 5
  }
})

const emit = defineEmits(['update:currentPage', 'update:pageSize', 'change'])

const localPageSize = ref(props.pageSize)

const totalPages = computed(() => {
  if (props.total <= 0) return 1
  return Math.ceil(props.total / props.pageSize)
})

const visiblePages = computed(() => {
  const pages = []
  const total = totalPages.value
  const current = props.currentPage
  const maxVisible = props.maxVisiblePages
  
  if (total <= maxVisible + 2) {
    for (let i = 1; i <= total; i++) {
      pages.push(i)
    }
  } else {
    const leftOffset = Math.floor(maxVisible / 2)
    let startPage = Math.max(1, current - leftOffset)
    let endPage = startPage + maxVisible - 1
    
    if (endPage > total) {
      endPage = total
      startPage = Math.max(1, endPage - maxVisible + 1)
    }
    
    if (startPage > 1) {
      pages.push(1)
      if (startPage > 2) {
        pages.push('...')
      }
    }
    
    for (let i = startPage; i <= endPage; i++) {
      pages.push(i)
    }
    
    if (endPage < total) {
      if (endPage < total - 1) {
        pages.push('...')
      }
      pages.push(total)
    }
  }
  
  return pages
})

function goPage(page) {
  if (page < 1 || page > totalPages.value || page === props.currentPage) {
    return
  }
  emit('update:currentPage', page)
  emit('change', { page, pageSize: props.pageSize })
}

function handlePageSizeChange() {
  emit('update:pageSize', localPageSize.value)
  emit('update:currentPage', 1)
  emit('change', { page: 1, pageSize: localPageSize.value })
}

watch(() => props.pageSize, (val) => {
  localPageSize.value = val
})
</script>

<style scoped>
.pagination-wrapper {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
  padding: 16px 0;
}

.pagination-info {
  font-size: 14px;
  color: #6c757d;
}

.page-size-selector {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: #6c757d;
}

.page-size-selector .form-select {
  width: auto;
  min-width: 80px;
}

.pagination {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
}

.page-link {
  min-width: 36px;
  text-align: center;
  padding: 6px 10px;
  font-size: 14px;
}

.page-item.active .page-link {
  background-color: #0d6efd;
  border-color: #0d6efd;
}

.page-item.disabled .page-link {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .pagination-wrapper {
    flex-direction: column;
    align-items: stretch;
  }
  
  .pagination-info,
  .page-size-selector {
    text-align: center;
    justify-content: center;
  }
  
  .pagination {
    justify-content: center;
  }
}
</style>

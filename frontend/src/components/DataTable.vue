<template>
  <div class="data-table">
    <div v-if="loading" class="table-loading">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">加载中...</span>
      </div>
    </div>
    
    <div v-else-if="items.length === 0" class="table-empty">
      <EmptyState 
        :type="emptyType" 
        :title="emptyTitle" 
        :description="emptyDescription"
      >
        <template #action v-if="$slots.emptyAction">
          <slot name="emptyAction"></slot>
        </template>
      </EmptyState>
    </div>
    
    <div v-else class="table-responsive">
      <table class="table table-hover">
        <thead>
          <tr>
            <th v-if="showSelection" class="selection-col">
              <input 
                type="checkbox" 
                class="form-check-input"
                :checked="isAllSelected"
                @change="toggleSelectAll"
              >
            </th>
            <th 
              v-for="col in columns" 
              :key="col.key"
              :class="{ 'sortable': col.sortable }"
              @click="handleSort(col)"
              :style="{ width: col.width }"
            >
              <span class="d-flex align-items-center">
                {{ col.title }}
                <span v-if="col.sortable" class="ms-1 sort-icon">
                  <i v-if="sortKey === col.key && sortOrder === 'asc'" class="bi bi-arrow-up"></i>
                  <i v-else-if="sortKey === col.key && sortOrder === 'desc'" class="bi bi-arrow-down"></i>
                  <i v-else class="bi bi-arrow-up-down text-muted opacity-50"></i>
                </span>
              </span>
            </th>
            <th v-if="showActions" class="actions-col" :style="{ width: actionsWidth }">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr 
            v-for="(item, index) in items" 
            :key="itemKey ? item[itemKey] : index"
            @click="handleRowClick(item, index)"
            :class="{ 'table-active': selectedItems.includes(item) }"
          >
            <td v-if="showSelection" class="selection-col" @click.stop>
              <input 
                type="checkbox" 
                class="form-check-input"
                :checked="selectedItems.includes(item)"
                @change="toggleSelect(item)"
              >
            </td>
            <td v-for="col in columns" :key="col.key">
              <slot :name="`cell-${col.key}`" :item="item" :index="index" :value="item[col.key]">
                {{ item[col.key] || col.defaultValue || '-' }}
              </slot>
            </td>
            <td v-if="showActions" class="actions-col" @click.stop>
              <div class="action-buttons">
                <slot name="actions" :item="item" :index="index">
                  <button 
                    v-if="hasViewAction"
                    type="button" 
                    class="btn btn-sm btn-outline-info"
                    @click="$emit('view', item)"
                  >
                    <i class="bi bi-eye"></i>
                  </button>
                  <button 
                    v-if="hasEditAction"
                    type="button" 
                    class="btn btn-sm btn-outline-primary"
                    @click="$emit('edit', item)"
                  >
                    <i class="bi bi-pencil"></i>
                  </button>
                  <button 
                    v-if="hasDeleteAction"
                    type="button" 
                    class="btn btn-sm btn-outline-danger"
                    @click="$emit('delete', item)"
                  >
                    <i class="bi bi-trash"></i>
                  </button>
                </slot>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    
    <Pagination
      v-if="showPagination && total > 0"
      v-model:current-page="page"
      v-model:page-size="pageSize"
      :total="total"
      @change="handlePageChange"
    />
  </div>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import EmptyState from './EmptyState.vue'
import Pagination from './Pagination.vue'

const props = defineProps({
  items: {
    type: Array,
    default: () => []
  },
  columns: {
    type: Array,
    required: true
  },
  total: {
    type: Number,
    default: 0
  },
  loading: {
    type: Boolean,
    default: false
  },
  page: {
    type: Number,
    default: 1
  },
  pageSize: {
    type: Number,
    default: 10
  },
  itemKey: {
    type: String,
    default: 'id'
  },
  showSelection: {
    type: Boolean,
    default: false
  },
  showActions: {
    type: Boolean,
    default: true
  },
  showPagination: {
    type: Boolean,
    default: true
  },
  actionsWidth: {
    type: String,
    default: '140px'
  },
  hasViewAction: {
    type: Boolean,
    default: false
  },
  hasEditAction: {
    type: Boolean,
    default: false
  },
  hasDeleteAction: {
    type: Boolean,
    default: false
  },
  emptyType: {
    type: String,
    default: 'empty'
  },
  emptyTitle: {
    type: String,
    default: '暂无数据'
  },
  emptyDescription: {
    type: String,
    default: '这里还没有任何内容'
  },
  sortKey: {
    type: String,
    default: ''
  },
  sortOrder: {
    type: String,
    default: 'asc'
  },
  rowClickable: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits([
  'update:page',
  'update:pageSize',
  'update:sortKey',
  'update:sortOrder',
  'view',
  'edit',
  'delete',
  'selection-change',
  'row-click',
  'sort-change',
  'page-change'
])

const selectedItems = ref([])

const isAllSelected = computed(() => {
  if (props.items.length === 0) return false
  return props.items.every(item => selectedItems.value.includes(item))
})

function toggleSelectAll(event) {
  if (event.target.checked) {
    selectedItems.value = [...props.items]
  } else {
    selectedItems.value = []
  }
  emit('selection-change', selectedItems.value)
}

function toggleSelect(item) {
  const index = selectedItems.value.indexOf(item)
  if (index > -1) {
    selectedItems.value.splice(index, 1)
  } else {
    selectedItems.value.push(item)
  }
  emit('selection-change', selectedItems.value)
}

function handleSort(col) {
  if (!col.sortable) return
  
  let newSortOrder = 'asc'
  if (props.sortKey === col.key) {
    newSortOrder = props.sortOrder === 'asc' ? 'desc' : 'asc'
  }
  
  emit('update:sortKey', col.key)
  emit('update:sortOrder', newSortOrder)
  emit('sort-change', { key: col.key, order: newSortOrder })
}

function handleRowClick(item, index) {
  if (props.rowClickable) {
    emit('row-click', item, index)
  }
}

function handlePageChange({ page, pageSize }) {
  emit('update:page', page)
  emit('update:pageSize', pageSize)
  emit('page-change', { page, pageSize })
}

watch(() => props.items, () => {
  selectedItems.value = []
}, { deep: true })
</script>

<style scoped>
.data-table {
  position: relative;
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
}

.table-loading {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60px;
}

.table-empty {
  padding: 40px;
}

.selection-col {
  width: 50px;
  text-align: center;
}

.actions-col {
  text-align: center;
  white-space: nowrap;
}

.sortable {
  cursor: pointer;
  user-select: none;
}

.sortable:hover {
  background-color: rgba(13, 110, 253, 0.05);
}

.sort-icon {
  display: inline-flex;
  flex-direction: column;
  line-height: 0.8;
}

.table-hover tbody tr:hover {
  background-color: rgba(13, 110, 253, 0.02);
}

.table-active {
  background-color: rgba(13, 110, 253, 0.08) !important;
}

.form-check-input {
  cursor: pointer;
}

.action-buttons {
  display: flex;
  gap: 4px;
  justify-content: center;
}

.action-buttons .btn {
  padding: 4px 8px;
}

@media (max-width: 768px) {
  .table-responsive {
    border-radius: 0;
  }
  
  .actions-col {
    position: sticky;
    right: 0;
    background: #fff;
    z-index: 1;
  }
  
  .table-hover tbody tr:hover .actions-col {
    background-color: rgba(13, 110, 253, 0.02);
  }
}
</style>

<template>
  <div class="search-bar">
    <form @submit.prevent="handleSearch">
      <div class="row g-2 align-items-end">
        <div class="col-auto" v-if="showSearch">
          <label class="form-label mb-0 d-none d-md-block">关键字</label>
          <div class="search-box">
            <input 
              type="text" 
              class="form-control"
              v-model="localSearch"
              :placeholder="searchPlaceholder"
            >
          </div>
        </div>
        
        <div class="col-auto" v-for="filter in filters" :key="filter.key">
          <label class="form-label mb-0 d-none d-md-block">{{ filter.label }}</label>
          <select 
            class="form-select"
            v-model="localFilters[filter.key]"
          >
            <option :value="filter.defaultValue || ''">{{ filter.allLabel || '全部' }}</option>
            <option 
              v-for="option in filter.options" 
              :key="option.value" 
              :value="option.value"
            >
              {{ option.label }}
            </option>
          </select>
        </div>
        
        <div class="col-auto">
          <button type="submit" class="btn btn-primary">
            <i class="bi bi-search me-1"></i>
            <span class="d-none d-md-inline">搜索</span>
          </button>
          <button type="button" class="btn btn-outline-secondary ms-1" @click="handleReset">
            <i class="bi bi-arrow-clockwise me-1"></i>
            <span class="d-none d-md-inline">重置</span>
          </button>
        </div>
        
        <div class="col-auto ms-md-auto">
          <slot name="actions"></slot>
        </div>
      </div>
    </form>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  modelValue: {
    type: String,
    default: ''
  },
  filtersModel: {
    type: Object,
    default: () => ({})
  },
  searchPlaceholder: {
    type: String,
    default: '搜索...'
  },
  showSearch: {
    type: Boolean,
    default: true
  },
  filters: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['update:modelValue', 'update:filtersModel', 'search', 'reset'])

const localSearch = ref(props.modelValue)
const localFilters = ref({ ...props.filtersModel })

function handleSearch() {
  emit('update:modelValue', localSearch.value)
  emit('update:filtersModel', { ...localFilters.value })
  emit('search', {
    search: localSearch.value,
    filters: { ...localFilters.value }
  })
}

function handleReset() {
  localSearch.value = ''
  localFilters.value = {}
  
  emit('update:modelValue', '')
  emit('update:filtersModel', {})
  emit('reset')
}

watch(() => props.modelValue, (val) => {
  localSearch.value = val
})

watch(() => props.filtersModel, (val) => {
  localFilters.value = { ...val }
}, { deep: true })
</script>

<style scoped>
.search-bar {
  padding: 16px;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
  margin-bottom: 16px;
}

.search-box {
  position: relative;
}

.search-box input {
  padding-left: 36px;
  min-width: 200px;
}

.search-box::before {
  content: '\F52A';
  font-family: 'bootstrap-icons';
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  color: #adb5bd;
  font-size: 16px;
}

@media (max-width: 768px) {
  .search-bar .row > div {
    width: 100%;
  }
  
  .search-box input {
    min-width: auto;
  }
  
  .search-bar .row > div:last-child {
    display: flex;
    gap: 8px;
  }
  
  .search-bar .row > div:last-child button {
    flex: 1;
  }
}
</style>

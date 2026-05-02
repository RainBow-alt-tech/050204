<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">车位管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增车位
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-3">
            <input type="text" class="form-control" placeholder="搜索车位号" v-model="searchParams.space_no" @keyup.enter="fetchData">
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="vacant">空闲</option>
              <option value="occupied">已占用</option>
            </select>
          </div>
          <div class="col-md-2">
            <button class="btn btn-outline-primary me-2" @click="fetchData">
              <i class="bi bi-search"></i> 搜索
            </button>
            <button class="btn btn-outline-secondary" @click="resetSearch">
              <i class="bi bi-arrow-clockwise"></i> 重置
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="table-responsive">
        <table class="table table-hover">
          <thead>
            <tr>
              <th>车位号</th>
              <th>位置</th>
              <th>类型</th>
              <th>面积(㎡)</th>
              <th>业主</th>
              <th>车牌号</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td>{{ item.space_no }}</td>
              <td>{{ item.location || '-' }}</td>
              <td>{{ item.space_type === 'indoor' ? '室内' : '室外' }}</td>
              <td>{{ item.area || 0 }}</td>
              <td>{{ item.owner_name || '-' }}</td>
              <td>{{ item.license_plate || '-' }}</td>
              <td>
                <span :class="item.status === 'occupied' ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.status === 'occupied' ? '已占用' : '空闲' }}
                </span>
              </td>
              <td>
                <button class="btn btn-sm btn-outline-primary me-1" @click="openModal(item)">
                  <i class="bi bi-pencil"></i>
                </button>
                <button class="btn btn-sm btn-outline-danger" @click="handleDelete(item)">
                  <i class="bi bi-trash"></i>
                </button>
              </td>
            </tr>
            <tr v-if="list.length === 0">
              <td colspan="8" class="text-center text-muted">暂无数据</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="card-footer d-flex justify-content-between align-items-center">
        <span>共 {{ total }} 条记录</span>
        <nav>
          <ul class="pagination mb-0">
            <li class="page-item" :class="{ disabled: currentPage <= 1 }">
              <a class="page-link" href="#" @click.prevent="changePage(currentPage - 1)">上一页</a>
            </li>
            <li 
              v-for="page in pages" 
              :key="page" 
              class="page-item" 
              :class="{ active: page === currentPage }"
            >
              <a class="page-link" href="#" @click.prevent="changePage(page)">{{ page }}</a>
            </li>
            <li class="page-item" :class="{ disabled: currentPage >= pages }">
              <a class="page-link" href="#" @click.prevent="changePage(currentPage + 1)">下一页</a>
            </li>
          </ul>
        </nav>
      </div>
    </div>

    <div class="modal fade" ref="modalRef" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">{{ isEdit ? '编辑车位' : '新增车位' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">车位号 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.space_no" required>
              </div>
              <div class="col-md-6">
                <label class="form-label">类型</label>
                <select class="form-select" v-model="form.space_type">
                  <option value="indoor">室内</option>
                  <option value="outdoor">室外</option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">位置</label>
                <input type="text" class="form-control" v-model="form.location">
              </div>
              <div class="col-md-6">
                <label class="form-label">面积(㎡)</label>
                <input type="number" step="0.01" class="form-control" v-model.number="form.area">
              </div>
              <div class="col-md-6">
                <label class="form-label">状态</label>
                <select class="form-select" v-model="form.status">
                  <option value="vacant">空闲</option>
                  <option value="occupied">已占用</option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">绑定业主</label>
                <select class="form-select" v-model="form.owner_id">
                  <option :value="null">请选择业主</option>
                  <option v-for="owner in owners" :key="owner.id" :value="owner.id">
                    {{ owner.name }} - {{ owner.phone }}
                  </option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">车牌号</label>
                <input type="text" class="form-control" v-model="form.license_plate">
              </div>
              <div class="col-md-6">
                <label class="form-label">开始日期</label>
                <input type="date" class="form-control" v-model="form.start_date">
              </div>
              <div class="col-12">
                <label class="form-label">备注</label>
                <textarea class="form-control" rows="2" v-model="form.remark"></textarea>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="button" class="btn btn-primary" @click="handleSubmit" :disabled="loading">
              <span v-if="loading" class="spinner-border spinner-border-sm me-1"></span>
              保存
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import * as bootstrap from 'bootstrap'
import api from '@/utils/api'

const list = ref([])
const total = ref(0)
const currentPage = ref(1)
const pages = ref(1)
const loading = ref(false)
const modalRef = ref(null)
const owners = ref([])
let modal = null

const searchParams = reactive({
  space_no: '',
  status: ''
})

const isEdit = ref(false)
const form = reactive({
  id: null,
  space_no: '',
  location: '',
  space_type: 'indoor',
  area: 0,
  status: 'vacant',
  owner_id: null,
  license_plate: '',
  start_date: '',
  end_date: '',
  remark: ''
})

function resetForm() {
  form.id = null
  form.space_no = ''
  form.location = ''
  form.space_type = 'indoor'
  form.area = 0
  form.status = 'vacant'
  form.owner_id = null
  form.license_plate = ''
  form.start_date = ''
  form.end_date = ''
  form.remark = ''
}

async function fetchOwners() {
  try {
    const response = await api.get('/owners', { params: { per_page: 100 } })
    owners.value = response.data.items
  } catch (error) {
    console.error('Failed to fetch owners:', error)
  }
}

async function fetchData() {
  try {
    const params = {
      page: currentPage.value,
      per_page: 10,
      ...searchParams
    }
    const response = await api.get('/parking-spaces', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch parking spaces:', error)
  }
}

function resetSearch() {
  searchParams.space_no = ''
  searchParams.status = ''
  currentPage.value = 1
  fetchData()
}

function changePage(page) {
  if (page < 1 || page > pages.value) return
  currentPage.value = page
  fetchData()
}

function openModal(item = null) {
  resetForm()
  if (item) {
    isEdit.value = true
    form.id = item.id
    form.space_no = item.space_no
    form.location = item.location || ''
    form.space_type = item.space_type
    form.area = item.area
    form.status = item.status
    form.owner_id = item.owner_id
    form.license_plate = item.license_plate || ''
    form.start_date = item.start_date || ''
    form.end_date = item.end_date || ''
    form.remark = item.remark || ''
  } else {
    isEdit.value = false
  }
  
  if (!modal) {
    modal = new bootstrap.Modal(modalRef.value)
  }
  modal.show()
}

async function handleSubmit() {
  if (!form.space_no) {
    alert('请填写车位号')
    return
  }
  
  loading.value = true
  try {
    if (isEdit.value) {
      await api.put(`/parking-spaces/${form.id}`, form)
    } else {
      await api.post('/parking-spaces', form)
    }
    modal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  } finally {
    loading.value = false
  }
}

function handleDelete(item) {
  if (!confirm('确定要删除该车位吗？')) return
  api.delete(`/parking-spaces/${item.id}`).then(() => {
    fetchData()
  }).catch(error => {
    alert(error.response?.data?.message || '删除失败')
  })
}

onMounted(() => {
  fetchOwners()
  fetchData()
})
</script>

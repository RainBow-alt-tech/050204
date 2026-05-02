<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">工单管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增工单
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.order_type" @change="fetchData">
              <option value="">全部类型</option>
              <option value="repair">报修</option>
              <option value="complaint">投诉</option>
              <option value="consult">咨询</option>
              <option value="other">其他</option>
            </select>
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="pending">待分配</option>
              <option value="assigned">已分配</option>
              <option value="processing">处理中</option>
              <option value="completed">已完成</option>
            </select>
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.priority" @change="fetchData">
              <option value="">全部优先级</option>
              <option value="urgent">紧急</option>
              <option value="high">高</option>
              <option value="normal">普通</option>
              <option value="low">低</option>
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
              <th>工单号</th>
              <th>类型</th>
              <th>标题</th>
              <th>业主</th>
              <th>优先级</th>
              <th>处理人</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td><small>{{ item.order_no }}</small></td>
              <td>{{ getOrderTypeText(item.order_type) }}</td>
              <td>{{ item.title }}</td>
              <td>{{ item.owner_name || '-' }}</td>
              <td>
                <span :class="getPriorityClass(item.priority)">
                  {{ item.priority }}
                </span>
              </td>
              <td>{{ item.handler_name || '-' }}</td>
              <td>
                <span :class="getOrderStatusClass(item.status)">
                  {{ getOrderStatusText(item.status) }}
                </span>
              </td>
              <td>
                <button class="btn btn-sm btn-outline-primary me-1" @click="viewDetail(item)">
                  <i class="bi bi-eye"></i>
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
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">新增工单</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">工单类型 <span class="text-danger">*</span></label>
                <select class="form-select" v-model="form.order_type" required>
                  <option value="repair">报修</option>
                  <option value="complaint">投诉</option>
                  <option value="consult">咨询</option>
                  <option value="other">其他</option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">优先级</label>
                <select class="form-select" v-model="form.priority">
                  <option value="low">低</option>
                  <option value="normal">普通</option>
                  <option value="high">高</option>
                  <option value="urgent">紧急</option>
                </select>
              </div>
              <div class="col-12">
                <label class="form-label">标题 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.title" required>
              </div>
              <div class="col-md-6">
                <label class="form-label">业主</label>
                <select class="form-select" v-model="form.owner_id">
                  <option :value="null">请选择业主</option>
                  <option v-for="owner in owners" :key="owner.id" :value="owner.id">
                    {{ owner.name }} - {{ owner.phone }}
                  </option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">联系电话</label>
                <input type="text" class="form-control" v-model="form.contact_phone">
              </div>
              <div class="col-12">
                <label class="form-label">位置</label>
                <input type="text" class="form-control" v-model="form.location">
              </div>
              <div class="col-12">
                <label class="form-label">问题描述</label>
                <textarea class="form-control" rows="4" v-model="form.description"></textarea>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="button" class="btn btn-primary" @click="handleSubmit" :disabled="loading">
              <span v-if="loading" class="spinner-border spinner-border-sm me-1"></span>
              提交
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="modal fade" ref="detailModalRef" tabindex="-1">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">工单详情</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body" v-if="currentOrder">
            <div class="row mb-3">
              <div class="col-md-4">
                <strong>工单号：</strong>{{ currentOrder.order_no }}
              </div>
              <div class="col-md-4">
                <strong>类型：</strong>{{ getOrderTypeText(currentOrder.order_type) }}
              </div>
              <div class="col-md-4">
                <strong>优先级：</strong>
                <span :class="getPriorityClass(currentOrder.priority)">{{ currentOrder.priority }}</span>
              </div>
            </div>
            <div class="row mb-3">
              <div class="col-md-4">
                <strong>业主：</strong>{{ currentOrder.owner_name || '-' }}
              </div>
              <div class="col-md-4">
                <strong>联系电话：</strong>{{ currentOrder.contact_phone || '-' }}
              </div>
              <div class="col-md-4">
                <strong>处理人：</strong>{{ currentOrder.handler_name || '-' }}
              </div>
            </div>
            <div class="row mb-3">
              <div class="col-md-6">
                <strong>位置：</strong>{{ currentOrder.location || '-' }}
              </div>
              <div class="col-md-6">
                <strong>状态：</strong>
                <span :class="getOrderStatusClass(currentOrder.status)">
                  {{ getOrderStatusText(currentOrder.status) }}
                </span>
              </div>
            </div>
            <div class="mb-3">
              <strong>标题：</strong>{{ currentOrder.title }}
            </div>
            <div class="mb-3">
              <strong>问题描述：</strong>
              <p class="mt-1">{{ currentOrder.description || '无' }}</p>
            </div>
            <div v-if="currentOrder.result" class="mb-3">
              <strong>处理结果：</strong>
              <p class="mt-1">{{ currentOrder.result }}</p>
            </div>
            <div class="row mb-3">
              <div class="col-md-4">
                <strong>创建时间：</strong>{{ formatDate(currentOrder.created_at) }}
              </div>
              <div v-if="currentOrder.started_at" class="col-md-4">
                <strong>开始时间：</strong>{{ formatDate(currentOrder.started_at) }}
              </div>
              <div v-if="currentOrder.completed_at" class="col-md-4">
                <strong>完成时间：</strong>{{ formatDate(currentOrder.completed_at) }}
              </div>
            </div>
            <div v-if="currentOrder.cost" class="mb-3">
              <strong>费用：</strong>¥{{ currentOrder.cost }}
            </div>
          </div>
          <div class="modal-footer">
            <button v-if="currentOrder?.status === 'pending'" type="button" class="btn btn-info" @click="showAssignModal = true">
              <i class="bi bi-person-plus"></i> 分配工单
            </button>
            <button v-if="currentOrder?.status === 'assigned'" type="button" class="btn btn-warning" @click="handleStartOrder">
              <i class="bi bi-play"></i> 开始处理
            </button>
            <button v-if="currentOrder?.status === 'processing'" type="button" class="btn btn-success" @click="showCompleteModal = true">
              <i class="bi bi-check"></i> 完成工单
            </button>
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">关闭</button>
          </div>
        </div>
      </div>
    </div>

    <div class="modal fade" ref="assignModalRef" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">分配工单</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="mb-3">
              <label class="form-label">选择处理人</label>
              <select class="form-select" v-model="assignForm.handler_id">
                <option :value="null">请选择处理人</option>
                <option v-for="user in users" :key="user.id" :value="user.id">
                  {{ user.real_name }} ({{ user.role_name }})
                </option>
              </select>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="button" class="btn btn-primary" @click="handleAssign" :disabled="!assignForm.handler_id">
              确认分配
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="modal fade" ref="completeModalRef" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">完成工单</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="mb-3">
              <label class="form-label">处理费用</label>
              <div class="input-group">
                <span class="input-group-text">¥</span>
                <input type="number" step="0.01" class="form-control" v-model.number="completeForm.cost">
              </div>
            </div>
            <div class="mb-3">
              <label class="form-label">处理结果</label>
              <textarea class="form-control" rows="4" v-model="completeForm.result"></textarea>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="button" class="btn btn-primary" @click="handleComplete">
              确认完成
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
import dayjs from 'dayjs'

const list = ref([])
const total = ref(0)
const currentPage = ref(1)
const pages = ref(1)
const loading = ref(false)
const owners = ref([])
const users = ref([])
const currentOrder = ref(null)

const modalRef = ref(null)
const detailModalRef = ref(null)
const assignModalRef = ref(null)
const completeModalRef = ref(null)

let modal = null
let detailModal = null
let assignModal = null
let completeModal = null

const showAssignModal = ref(false)
const showCompleteModal = ref(false)

const searchParams = reactive({
  order_type: '',
  status: '',
  priority: ''
})

const form = reactive({
  order_type: 'repair',
  title: '',
  description: '',
  owner_id: null,
  owner_name: '',
  contact_phone: '',
  house_id: null,
  location: '',
  priority: 'normal'
})

const assignForm = reactive({
  handler_id: null
})

const completeForm = reactive({
  cost: 0,
  result: ''
})

function getOrderTypeText(type) {
  const texts = {
    repair: '报修',
    complaint: '投诉',
    consult: '咨询',
    other: '其他'
  }
  return texts[type] || type
}

function getOrderStatusClass(status) {
  const classes = {
    pending: 'badge bg-secondary',
    assigned: 'badge bg-info',
    processing: 'badge bg-warning',
    completed: 'badge bg-success'
  }
  return classes[status] || 'badge bg-secondary'
}

function getOrderStatusText(status) {
  const texts = {
    pending: '待分配',
    assigned: '已分配',
    processing: '处理中',
    completed: '已完成'
  }
  return texts[status] || status
}

function getPriorityClass(priority) {
  const classes = {
    urgent: 'badge bg-danger',
    high: 'badge bg-warning text-dark',
    normal: 'badge bg-secondary',
    low: 'badge bg-info'
  }
  return classes[priority] || 'badge bg-secondary'
}

function formatDate(dateStr) {
  return dateStr ? dayjs(dateStr).format('YYYY-MM-DD HH:mm') : '-'
}

async function fetchData() {
  try {
    const params = {
      page: currentPage.value,
      per_page: 10,
      ...searchParams
    }
    const response = await api.get('/work-orders', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch work orders:', error)
  }
}

async function fetchOwners() {
  try {
    const response = await api.get('/owners', { params: { per_page: 100 } })
    owners.value = response.data.items
  } catch (error) {
    console.error('Failed to fetch owners:', error)
  }
}

async function fetchUsers() {
  try {
    const response = await api.get('/users', { params: { per_page: 100 } })
    users.value = response.data.items
  } catch (error) {
    console.error('Failed to fetch users:', error)
  }
}

function resetSearch() {
  searchParams.order_type = ''
  searchParams.status = ''
  searchParams.priority = ''
  currentPage.value = 1
  fetchData()
}

function changePage(page) {
  if (page < 1 || page > pages.value) return
  currentPage.value = page
  fetchData()
}

function resetForm() {
  form.order_type = 'repair'
  form.title = ''
  form.description = ''
  form.owner_id = null
  form.contact_phone = ''
  form.location = ''
  form.priority = 'normal'
}

function openModal() {
  resetForm()
  if (!modal) {
    modal = new bootstrap.Modal(modalRef.value)
  }
  modal.show()
}

async function handleSubmit() {
  if (!form.title) {
    alert('请填写标题')
    return
  }
  
  const owner = owners.value.find(o => o.id === form.owner_id)
  if (owner) {
    form.owner_name = owner.name
  }
  
  loading.value = true
  try {
    await api.post('/work-orders', form)
    modal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  } finally {
    loading.value = false
  }
}

async function viewDetail(order) {
  try {
    const response = await api.get(`/work-orders/${order.id}`)
    currentOrder.value = response.data
    
    if (!detailModal) {
      detailModal = new bootstrap.Modal(detailModalRef.value)
    }
    detailModal.show()
  } catch (error) {
    alert('获取详情失败')
  }
}

async function handleAssign() {
  if (!assignForm.handler_id) {
    alert('请选择处理人')
    return
  }
  
  try {
    await api.post(`/work-orders/${currentOrder.value.id}/assign`, {
      handler_id: assignForm.handler_id
    })
    assignModal.hide()
    detailModal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  }
}

async function handleStartOrder() {
  try {
    await api.post(`/work-orders/${currentOrder.value.id}/start`)
    detailModal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  }
}

async function handleComplete() {
  if (!completeForm.result) {
    alert('请填写处理结果')
    return
  }
  
  try {
    await api.post(`/work-orders/${currentOrder.value.id}/complete`, completeForm)
    completeModal.hide()
    detailModal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  }
}

onMounted(() => {
  fetchData()
  fetchOwners()
  fetchUsers()
})
</script>

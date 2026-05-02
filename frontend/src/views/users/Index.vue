<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">系统用户</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增用户
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-3">
            <input type="text" class="form-control" placeholder="搜索用户名/姓名/电话" v-model="searchParams.search" @keyup.enter="fetchData">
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
              <th>用户名</th>
              <th>姓名</th>
              <th>电话</th>
              <th>邮箱</th>
              <th>角色</th>
              <th>状态</th>
              <th>创建时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td>{{ item.username }}</td>
              <td>{{ item.real_name }}</td>
              <td>{{ item.phone || '-' }}</td>
              <td>{{ item.email || '-' }}</td>
              <td>
                <span class="badge bg-info">{{ item.role_name || '-' }}</span>
              </td>
              <td>
                <span :class="item.status === 'active' ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.status === 'active' ? '正常' : '禁用' }}
                </span>
              </td>
              <td>{{ formatDate(item.created_at) }}</td>
              <td>
                <button class="btn btn-sm btn-outline-primary me-1" @click="openModal(item)">
                  <i class="bi bi-pencil"></i>
                </button>
                <button class="btn btn-sm btn-outline-warning me-1" @click="resetPassword(item)">
                  <i class="bi bi-key"></i>
                </button>
                <button v-if="item.username !== 'admin'" class="btn btn-sm btn-outline-danger" @click="handleDelete(item)">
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
            <h5 class="modal-title">{{ isEdit ? '编辑用户' : '新增用户' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">用户名 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.username" :disabled="isEdit" required>
              </div>
              <div class="col-md-6">
                <label class="form-label">姓名 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.real_name" required>
              </div>
              <div class="col-md-6" v-if="!isEdit">
                <label class="form-label">密码</label>
                <input type="password" class="form-control" v-model="form.password" placeholder="默认: 123456">
              </div>
              <div class="col-md-6">
                <label class="form-label">角色 <span class="text-danger">*</span></label>
                <select class="form-select" v-model="form.role_id" required>
                  <option :value="null">请选择角色</option>
                  <option v-for="role in roles" :key="role.id" :value="role.id">
                    {{ role.name }}
                  </option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">电话</label>
                <input type="text" class="form-control" v-model="form.phone">
              </div>
              <div class="col-md-6">
                <label class="form-label">邮箱</label>
                <input type="email" class="form-control" v-model="form.email">
              </div>
              <div class="col-md-6" v-if="isEdit">
                <label class="form-label">状态</label>
                <select class="form-select" v-model="form.status">
                  <option value="active">正常</option>
                  <option value="inactive">禁用</option>
                </select>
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
import dayjs from 'dayjs'

const list = ref([])
const total = ref(0)
const currentPage = ref(1)
const pages = ref(1)
const loading = ref(false)
const isEdit = ref(false)
const roles = ref([])

const modalRef = ref(null)
let modal = null

const searchParams = reactive({
  search: ''
})

const form = reactive({
  id: null,
  username: '',
  password: '',
  real_name: '',
  phone: '',
  email: '',
  role_id: null,
  status: 'active'
})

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
    const response = await api.get('/users', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch users:', error)
  }
}

async function fetchRoles() {
  try {
    const response = await api.get('/users/roles')
    roles.value = response.data
  } catch (error) {
    console.error('Failed to fetch roles:', error)
  }
}

function resetSearch() {
  searchParams.search = ''
  currentPage.value = 1
  fetchData()
}

function changePage(page) {
  if (page < 1 || page > pages.value) return
  currentPage.value = page
  fetchData()
}

function resetForm() {
  form.id = null
  form.username = ''
  form.password = ''
  form.real_name = ''
  form.phone = ''
  form.email = ''
  form.role_id = null
  form.status = 'active'
}

function openModal(item = null) {
  resetForm()
  if (item) {
    isEdit.value = true
    form.id = item.id
    form.username = item.username
    form.real_name = item.real_name
    form.phone = item.phone || ''
    form.email = item.email || ''
    form.role_id = item.role_id
    form.status = item.status
  } else {
    isEdit.value = false
  }
  
  if (!modal) {
    modal = new bootstrap.Modal(modalRef.value)
  }
  modal.show()
}

async function handleSubmit() {
  if (!form.username || !form.real_name || !form.role_id) {
    alert('请填写必填项')
    return
  }
  
  loading.value = true
  try {
    if (isEdit.value) {
      await api.put(`/users/${form.id}`, form)
    } else {
      await api.post('/users', form)
    }
    modal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  } finally {
    loading.value = false
  }
}

function resetPassword(item) {
  if (!confirm(`确定要重置用户 ${item.real_name} 的密码吗？\n新密码将重置为: 123456`)) return
  
  api.put(`/users/${item.id}`, { password: '123456' }).then(() => {
    alert('密码已重置为: 123456')
  }).catch(error => {
    alert(error.response?.data?.message || '操作失败')
  })
}

function handleDelete(item) {
  if (!confirm('确定要删除该用户吗？')) return
  api.delete(`/users/${item.id}`).then(() => {
    fetchData()
  }).catch(error => {
    alert(error.response?.data?.message || '删除失败')
  })
}

onMounted(() => {
  fetchData()
  fetchRoles()
})
</script>

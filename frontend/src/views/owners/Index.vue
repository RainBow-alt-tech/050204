<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">业主管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增业主
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-3">
            <input 
              type="text" 
              class="form-control" 
              placeholder="搜索姓名/电话/身份证"
              v-model="searchParams.search"
              @keyup.enter="fetchData"
            >
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="active">正常</option>
              <option value="inactive">禁用</option>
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
              <th>姓名</th>
              <th>性别</th>
              <th>电话</th>
              <th>身份证号</th>
              <th>房屋数</th>
              <th>车位数</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td>{{ item.name }}</td>
              <td>{{ item.gender || '-' }}</td>
              <td>{{ item.phone }}</td>
              <td>{{ item.id_card || '-' }}</td>
              <td>{{ item.house_count || 0 }}</td>
              <td>{{ item.parking_count || 0 }}</td>
              <td>
                <span :class="item.status === 'active' ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.status === 'active' ? '正常' : '禁用' }}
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
            <h5 class="modal-title">{{ isEdit ? '编辑业主' : '新增业主' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="handleSubmit">
              <div class="mb-3">
                <label class="form-label">姓名 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.name" required>
              </div>
              <div class="mb-3">
                <label class="form-label">性别</label>
                <select class="form-select" v-model="form.gender">
                  <option value="">请选择</option>
                  <option value="男">男</option>
                  <option value="女">女</option>
                </select>
              </div>
              <div class="mb-3">
                <label class="form-label">电话 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.phone" required>
              </div>
              <div class="mb-3">
                <label class="form-label">身份证号</label>
                <input type="text" class="form-control" v-model="form.id_card">
              </div>
              <div class="mb-3">
                <label class="form-label">邮箱</label>
                <input type="email" class="form-control" v-model="form.email">
              </div>
              <div class="mb-3">
                <label class="form-label">地址</label>
                <input type="text" class="form-control" v-model="form.address">
              </div>
              <div class="mb-3" v-if="isEdit">
                <label class="form-label">状态</label>
                <select class="form-select" v-model="form.status">
                  <option value="active">正常</option>
                  <option value="inactive">禁用</option>
                </select>
              </div>
              <div class="mb-3">
                <label class="form-label">备注</label>
                <textarea class="form-control" rows="3" v-model="form.remark"></textarea>
              </div>
            </form>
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
import { ref, reactive, onMounted, watch } from 'vue'
import * as bootstrap from 'bootstrap'
import api from '@/utils/api'

const list = ref([])
const total = ref(0)
const currentPage = ref(1)
const pages = ref(1)
const loading = ref(false)
const modalRef = ref(null)
let modal = null

const searchParams = reactive({
  search: '',
  status: ''
})

const isEdit = ref(false)
const form = reactive({
  id: null,
  name: '',
  gender: '',
  phone: '',
  id_card: '',
  email: '',
  address: '',
  status: 'active',
  remark: ''
})

function resetForm() {
  form.id = null
  form.name = ''
  form.gender = ''
  form.phone = ''
  form.id_card = ''
  form.email = ''
  form.address = ''
  form.status = 'active'
  form.remark = ''
}

async function fetchData() {
  try {
    const params = {
      page: currentPage.value,
      per_page: 10,
      ...searchParams
    }
    const response = await api.get('/owners', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch owners:', error)
  }
}

function resetSearch() {
  searchParams.search = ''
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
    form.name = item.name
    form.gender = item.gender || ''
    form.phone = item.phone
    form.id_card = item.id_card || ''
    form.email = item.email || ''
    form.address = item.address || ''
    form.status = item.status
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
  if (!form.name || !form.phone) {
    alert('请填写必填项')
    return
  }
  
  loading.value = true
  try {
    if (isEdit.value) {
      await api.put(`/owners/${form.id}`, form)
    } else {
      await api.post('/owners', form)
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
  if (!confirm('确定要删除该业主吗？')) return
  api.delete(`/owners/${item.id}`).then(() => {
    fetchData()
  }).catch(error => {
    alert(error.response?.data?.message || '删除失败')
  })
}

onMounted(() => {
  fetchData()
})
</script>

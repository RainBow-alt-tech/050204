<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">访客管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增访客
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-3">
            <input type="text" class="form-control" placeholder="搜索访客姓名" v-model="searchParams.visitor_name" @keyup.enter="fetchData">
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="visiting">访问中</option>
              <option value="left">已离开</option>
            </select>
          </div>
          <div class="col-md-2">
            <input type="date" class="form-control" v-model="searchParams.visit_date" @change="fetchData">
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
              <th>访客姓名</th>
              <th>电话</th>
              <th>访问人数</th>
              <th>被访人</th>
              <th>访问日期</th>
              <th>进入时间</th>
              <th>离开时间</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td>{{ item.visitor_name }}</td>
              <td>{{ item.phone || '-' }}</td>
              <td>{{ item.visitor_count || 1 }}</td>
              <td>{{ item.visited_owner_name || '-' }}</td>
              <td>{{ item.visit_date }}</td>
              <td>{{ item.start_time || '-' }}</td>
              <td>{{ item.end_time || '-' }}</td>
              <td>
                <span :class="item.status === 'visiting' ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.status === 'visiting' ? '访问中' : '已离开' }}
                </span>
              </td>
              <td>
                <button 
                  v-if="item.status === 'visiting'" 
                  class="btn btn-sm btn-warning me-1" 
                  @click="handleCheckout(item)"
                >
                  <i class="bi bi-box-arrow-left"></i> 签出
                </button>
                <button class="btn btn-sm btn-outline-primary me-1" @click="openModal(item)">
                  <i class="bi bi-pencil"></i>
                </button>
                <button class="btn btn-sm btn-outline-danger" @click="handleDelete(item)">
                  <i class="bi bi-trash"></i>
                </button>
              </td>
            </tr>
            <tr v-if="list.length === 0">
              <td colspan="9" class="text-center text-muted">暂无数据</td>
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
            <h5 class="modal-title">{{ isEdit ? '编辑访客' : '新增访客' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">访客姓名 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.visitor_name" required>
              </div>
              <div class="col-md-6">
                <label class="form-label">联系电话</label>
                <input type="text" class="form-control" v-model="form.phone">
              </div>
              <div class="col-md-4">
                <label class="form-label">身份证号</label>
                <input type="text" class="form-control" v-model="form.id_card">
              </div>
              <div class="col-md-4">
                <label class="form-label">性别</label>
                <select class="form-select" v-model="form.gender">
                  <option value="">请选择</option>
                  <option value="男">男</option>
                  <option value="女">女</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label">访问人数</label>
                <input type="number" class="form-control" v-model.number="form.visitor_count" min="1">
              </div>
              <div class="col-md-6">
                <label class="form-label">被访业主</label>
                <select class="form-select" v-model="form.visited_owner_id">
                  <option :value="null">请选择业主</option>
                  <option v-for="owner in owners" :key="owner.id" :value="owner.id">
                    {{ owner.name }} - {{ owner.phone }}
                  </option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">被访人姓名</label>
                <input type="text" class="form-control" v-model="form.visited_owner_name">
              </div>
              <div class="col-md-6">
                <label class="form-label">访问地址</label>
                <input type="text" class="form-control" v-model="form.visited_address">
              </div>
              <div class="col-md-6">
                <label class="form-label">车牌号</label>
                <input type="text" class="form-control" v-model="form.vehicle_license">
              </div>
              <div class="col-md-4">
                <label class="form-label">访问日期</label>
                <input type="date" class="form-control" v-model="form.visit_date">
              </div>
              <div class="col-md-4">
                <label class="form-label">进入时间</label>
                <input type="time" class="form-control" v-model="form.start_time">
              </div>
              <div class="col-md-4">
                <label class="form-label">访问目的</label>
                <select class="form-select" v-model="form.visit_purpose">
                  <option value="">请选择</option>
                  <option value="探亲">探亲</option>
                  <option value="访友">访友</option>
                  <option value="装修">装修</option>
                  <option value="送货">送货</option>
                  <option value="其他">其他</option>
                </select>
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
import dayjs from 'dayjs'

const list = ref([])
const total = ref(0)
const currentPage = ref(1)
const pages = ref(1)
const loading = ref(false)
const isEdit = ref(false)
const owners = ref([])

const modalRef = ref(null)
let modal = null

const searchParams = reactive({
  visitor_name: '',
  status: '',
  visit_date: ''
})

const form = reactive({
  id: null,
  visitor_name: '',
  phone: '',
  id_card: '',
  gender: '',
  visitor_count: 1,
  visit_date: '',
  start_time: '',
  visit_purpose: '',
  visited_owner_id: null,
  visited_owner_name: '',
  visited_house_id: null,
  visited_address: '',
  vehicle_license: '',
  remark: ''
})

async function fetchData() {
  try {
    const params = {
      page: currentPage.value,
      per_page: 10,
      ...searchParams
    }
    const response = await api.get('/visitors', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch visitors:', error)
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

function resetSearch() {
  searchParams.visitor_name = ''
  searchParams.status = ''
  searchParams.visit_date = ''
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
  form.visitor_name = ''
  form.phone = ''
  form.id_card = ''
  form.gender = ''
  form.visitor_count = 1
  form.visit_date = dayjs().format('YYYY-MM-DD')
  form.start_time = dayjs().format('HH:mm')
  form.visit_purpose = ''
  form.visited_owner_id = null
  form.visited_owner_name = ''
  form.visited_address = ''
  form.vehicle_license = ''
  form.remark = ''
}

function openModal(item = null) {
  resetForm()
  if (item) {
    isEdit.value = true
    form.id = item.id
    form.visitor_name = item.visitor_name
    form.phone = item.phone || ''
    form.id_card = item.id_card || ''
    form.gender = item.gender || ''
    form.visitor_count = item.visitor_count || 1
    form.visit_date = item.visit_date || ''
    form.start_time = item.start_time ? item.start_time.substring(0, 5) : ''
    form.visit_purpose = item.visit_purpose || ''
    form.visited_owner_id = item.visited_owner_id
    form.visited_owner_name = item.visited_owner_name || ''
    form.visited_address = item.visited_address || ''
    form.vehicle_license = item.vehicle_license || ''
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
  if (!form.visitor_name) {
    alert('请填写访客姓名')
    return
  }
  
  const owner = owners.value.find(o => o.id === form.visited_owner_id)
  if (owner && !form.visited_owner_name) {
    form.visited_owner_name = owner.name
  }
  
  loading.value = true
  try {
    if (isEdit.value) {
      await api.put(`/visitors/${form.id}`, form)
    } else {
      await api.post('/visitors', form)
    }
    modal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  } finally {
    loading.value = false
  }
}

async function handleCheckout(item) {
  if (!confirm('确定要签出该访客吗？')) return
  
  try {
    await api.post(`/visitors/${item.id}/checkout`)
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  }
}

function handleDelete(item) {
  if (!confirm('确定要删除该访客记录吗？')) return
  api.delete(`/visitors/${item.id}`).then(() => {
    fetchData()
  }).catch(error => {
    alert(error.response?.data?.message || '删除失败')
  })
}

onMounted(() => {
  fetchData()
  fetchOwners()
})
</script>

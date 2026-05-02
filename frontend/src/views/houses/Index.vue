<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">房屋管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增房屋
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-3">
            <input type="text" class="form-control" placeholder="搜索楼栋号" v-model="searchParams.building_no" @keyup.enter="fetchData">
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="vacant">空置</option>
              <option value="occupied">已入住</option>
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
              <th>楼栋号</th>
              <th>单元号</th>
              <th>房间号</th>
              <th>楼层</th>
              <th>面积(㎡)</th>
              <th>户型</th>
              <th>业主</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td>{{ item.building_no }}</td>
              <td>{{ item.unit_no }}</td>
              <td>{{ item.room_no }}</td>
              <td>{{ item.floor || '-' }}</td>
              <td>{{ item.area || 0 }}</td>
              <td>{{ item.house_type || '-' }}</td>
              <td>{{ item.owner_name || '-' }}</td>
              <td>
                <span :class="item.status === 'occupied' ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.status === 'occupied' ? '已入住' : '空置' }}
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
            <h5 class="modal-title">{{ isEdit ? '编辑房屋' : '新增房屋' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-md-4">
                <label class="form-label">楼栋号 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.building_no" required>
              </div>
              <div class="col-md-4">
                <label class="form-label">单元号 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.unit_no" required>
              </div>
              <div class="col-md-4">
                <label class="form-label">房间号 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.room_no" required>
              </div>
              <div class="col-md-3">
                <label class="form-label">楼层</label>
                <input type="number" class="form-control" v-model.number="form.floor">
              </div>
              <div class="col-md-3">
                <label class="form-label">面积(㎡)</label>
                <input type="number" step="0.01" class="form-control" v-model.number="form.area">
              </div>
              <div class="col-md-3">
                <label class="form-label">户型</label>
                <select class="form-select" v-model="form.house_type">
                  <option value="">请选择</option>
                  <option value="一室一厅">一室一厅</option>
                  <option value="两室一厅">两室一厅</option>
                  <option value="两室两厅">两室两厅</option>
                  <option value="三室一厅">三室一厅</option>
                  <option value="三室两厅">三室两厅</option>
                  <option value="四室两厅">四室两厅</option>
                </select>
              </div>
              <div class="col-md-3">
                <label class="form-label">状态</label>
                <select class="form-select" v-model="form.status">
                  <option value="vacant">空置</option>
                  <option value="occupied">已入住</option>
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
                <label class="form-label">购房日期</label>
                <input type="date" class="form-control" v-model="form.purchase_date">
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
  building_no: '',
  status: ''
})

const isEdit = ref(false)
const form = reactive({
  id: null,
  building_no: '',
  unit_no: '',
  room_no: '',
  floor: null,
  area: 0,
  house_type: '',
  status: 'vacant',
  owner_id: null,
  purchase_date: '',
  remark: ''
})

function resetForm() {
  form.id = null
  form.building_no = ''
  form.unit_no = ''
  form.room_no = ''
  form.floor = null
  form.area = 0
  form.house_type = ''
  form.status = 'vacant'
  form.owner_id = null
  form.purchase_date = ''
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
    const response = await api.get('/houses', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch houses:', error)
  }
}

function resetSearch() {
  searchParams.building_no = ''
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
    form.building_no = item.building_no
    form.unit_no = item.unit_no
    form.room_no = item.room_no
    form.floor = item.floor
    form.area = item.area
    form.house_type = item.house_type || ''
    form.status = item.status
    form.owner_id = item.owner_id
    form.purchase_date = item.purchase_date || ''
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
  if (!form.building_no || !form.unit_no || !form.room_no) {
    alert('请填写必填项')
    return
  }
  
  loading.value = true
  try {
    if (isEdit.value) {
      await api.put(`/houses/${form.id}`, form)
    } else {
      await api.post('/houses', form)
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
  if (!confirm('确定要删除该房屋吗？')) return
  api.delete(`/houses/${item.id}`).then(() => {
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

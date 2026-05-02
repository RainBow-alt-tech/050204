<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">公告管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 发布公告
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.notice_type" @change="fetchData">
              <option value="">全部类型</option>
              <option value="announcement">公告</option>
              <option value="notification">通知</option>
              <option value="news">新闻</option>
            </select>
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="published">已发布</option>
              <option value="draft">草稿</option>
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
              <th>标题</th>
              <th>类型</th>
              <th>优先级</th>
              <th>是否置顶</th>
              <th>浏览量</th>
              <th>发布时间</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td>
                {{ item.title }}
                <span v-if="item.is_top" class="badge bg-danger ms-1">置顶</span>
              </td>
              <td>{{ getNoticeTypeText(item.notice_type) }}</td>
              <td>
                <span :class="getPriorityClass(item.priority)">
                  {{ item.priority }}
                </span>
              </td>
              <td>
                <span :class="item.is_top ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.is_top ? '是' : '否' }}
                </span>
              </td>
              <td>{{ item.view_count || 0 }}</td>
              <td>{{ formatDate(item.created_at) }}</td>
              <td>
                <span :class="item.status === 'published' ? 'badge bg-success' : 'badge bg-secondary'">
                  {{ item.status === 'published' ? '已发布' : '草稿' }}
                </span>
              </td>
              <td>
                <button class="btn btn-sm btn-outline-primary me-1" @click="viewDetail(item)">
                  <i class="bi bi-eye"></i>
                </button>
                <button class="btn btn-sm btn-outline-warning me-1" @click="openModal(item)">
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
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">{{ isEdit ? '编辑公告' : '发布公告' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-12">
                <label class="form-label">标题 <span class="text-danger">*</span></label>
                <input type="text" class="form-control" v-model="form.title" required>
              </div>
              <div class="col-md-4">
                <label class="form-label">类型</label>
                <select class="form-select" v-model="form.notice_type">
                  <option value="announcement">公告</option>
                  <option value="notification">通知</option>
                  <option value="news">新闻</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label">优先级</label>
                <select class="form-select" v-model="form.priority">
                  <option value="normal">普通</option>
                  <option value="high">重要</option>
                  <option value="urgent">紧急</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label">状态</label>
                <select class="form-select" v-model="form.status">
                  <option value="published">已发布</option>
                  <option value="draft">草稿</option>
                </select>
              </div>
              <div class="col-md-4">
                <div class="form-check mt-2">
                  <input class="form-check-input" type="checkbox" id="isTop" v-model="form.is_top">
                  <label class="form-check-label" for="isTop">
                    置顶
                  </label>
                </div>
              </div>
              <div class="col-md-4">
                <label class="form-label">开始日期</label>
                <input type="date" class="form-control" v-model="form.start_date">
              </div>
              <div class="col-md-4">
                <label class="form-label">结束日期</label>
                <input type="date" class="form-control" v-model="form.end_date">
              </div>
              <div class="col-12">
                <label class="form-label">内容 <span class="text-danger">*</span></label>
                <textarea class="form-control" rows="8" v-model="form.content"></textarea>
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

    <div class="modal fade" ref="detailModalRef" tabindex="-1">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">公告详情</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body" v-if="currentNotice">
            <div class="mb-3 text-center">
              <h4>{{ currentNotice.title }}</h4>
              <div class="text-muted mt-2">
                <small>
                  类型: {{ getNoticeTypeText(currentNotice.notice_type) }} | 
                  发布人: {{ currentNotice.creator_name || '-' }} | 
                  发布时间: {{ formatDate(currentNotice.created_at) }} | 
                  浏览: {{ currentNotice.view_count || 0 }}次
                </small>
              </div>
            </div>
            <hr>
            <div class="mt-3" style="white-space: pre-wrap;">{{ currentNotice.content }}</div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">关闭</button>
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
const currentNotice = ref(null)

const modalRef = ref(null)
const detailModalRef = ref(null)

let modal = null
let detailModal = null

const searchParams = reactive({
  notice_type: '',
  status: ''
})

const form = reactive({
  id: null,
  title: '',
  content: '',
  notice_type: 'announcement',
  priority: 'normal',
  is_top: false,
  start_date: '',
  end_date: '',
  status: 'published',
  remark: ''
})

function getNoticeTypeText(type) {
  const texts = {
    announcement: '公告',
    notification: '通知',
    news: '新闻'
  }
  return texts[type] || type
}

function getPriorityClass(priority) {
  const classes = {
    urgent: 'badge bg-danger',
    high: 'badge bg-warning text-dark',
    normal: 'badge bg-secondary'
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
    const response = await api.get('/notices', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch notices:', error)
  }
}

function resetSearch() {
  searchParams.notice_type = ''
  searchParams.status = ''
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
  form.title = ''
  form.content = ''
  form.notice_type = 'announcement'
  form.priority = 'normal'
  form.is_top = false
  form.start_date = ''
  form.end_date = ''
  form.status = 'published'
  form.remark = ''
}

function openModal(item = null) {
  resetForm()
  if (item) {
    isEdit.value = true
    form.id = item.id
    form.title = item.title
    form.content = item.content
    form.notice_type = item.notice_type
    form.priority = item.priority
    form.is_top = item.is_top
    form.start_date = item.start_date || ''
    form.end_date = item.end_date || ''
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
  if (!form.title || !form.content) {
    alert('请填写标题和内容')
    return
  }
  
  loading.value = true
  try {
    if (isEdit.value) {
      await api.put(`/notices/${form.id}`, form)
    } else {
      await api.post('/notices', form)
    }
    modal.hide()
    fetchData()
  } catch (error) {
    alert(error.response?.data?.message || '操作失败')
  } finally {
    loading.value = false
  }
}

async function viewDetail(notice) {
  try {
    const response = await api.get(`/notices/${notice.id}`)
    currentNotice.value = response.data
    
    if (!detailModal) {
      detailModal = new bootstrap.Modal(detailModalRef.value)
    }
    detailModal.show()
  } catch (error) {
    alert('获取详情失败')
  }
}

function handleDelete(item) {
  if (!confirm('确定要删除该公告吗？')) return
  api.delete(`/notices/${item.id}`).then(() => {
    fetchData()
  }).catch(error => {
    alert(error.response?.data?.message || '删除失败')
  })
}

onMounted(() => {
  fetchData()
})
</script>

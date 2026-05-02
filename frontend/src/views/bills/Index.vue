<template>
  <div>
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">费用管理</h1>
      <div class="btn-toolbar mb-2 mb-md-0">
        <button class="btn btn-sm btn-success me-2" @click="showGenerateModal = true">
          <i class="bi bi-magic"></i> 批量生成账单
        </button>
        <button class="btn btn-sm btn-primary" @click="openModal()">
          <i class="bi bi-plus-lg"></i> 新增账单
        </button>
      </div>
    </div>

    <div class="card mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.bill_type" @change="fetchData">
              <option value="">全部类型</option>
              <option value="property">物业费</option>
              <option value="parking">停车费</option>
              <option value="water">水费</option>
              <option value="electricity">电费</option>
              <option value="other">其他</option>
            </select>
          </div>
          <div class="col-md-2">
            <select class="form-select" v-model="searchParams.status" @change="fetchData">
              <option value="">全部状态</option>
              <option value="pending">待缴费</option>
              <option value="partial">部分缴费</option>
              <option value="paid">已缴费</option>
            </select>
          </div>
          <div class="col-md-2">
            <input type="text" class="form-control" placeholder="账单月份 (如: 2024-01)" v-model="searchParams.billing_month" @keyup.enter="fetchData">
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
              <th>账单号</th>
              <th>类型</th>
              <th>业主</th>
              <th>账单月份</th>
              <th>金额</th>
              <th>已缴</th>
              <th>待缴</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in list" :key="item.id">
              <td><small>{{ item.bill_no }}</small></td>
              <td>{{ getBillTypeText(item.bill_type) }}</td>
              <td>{{ item.owner_name || '-' }}</td>
              <td>{{ item.billing_month }}</td>
              <td>¥{{ item.amount }}</td>
              <td>¥{{ item.paid_amount }}</td>
              <td>¥{{ item.unpaid_amount }}</td>
              <td>
                <span :class="getBillStatusClass(item.status)">
                  {{ getBillStatusText(item.status) }}
                </span>
              </td>
              <td>
                <button 
                  v-if="item.status !== 'paid'" 
                  class="btn btn-sm btn-success me-1" 
                  @click="openPayModal(item)"
                >
                  <i class="bi bi-cash"></i> 缴费
                </button>
                <button class="btn btn-sm btn-outline-primary me-1" @click="viewDetail(item)">
                  <i class="bi bi-eye"></i>
                </button>
                <button v-if="item.status === 'pending'" class="btn btn-sm btn-outline-danger" @click="handleDelete(item)">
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

    <div class="modal fade" ref="generateModalRef" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">批量生成账单</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="mb-3">
              <label class="form-label">账单月份 <span class="text-danger">*</span></label>
              <input type="month" class="form-control" v-model="generateForm.billing_month">
            </div>
            <div class="mb-3">
              <label class="form-label">账单类型 <span class="text-danger">*</span></label>
              <select class="form-select" v-model="generateForm.bill_type">
                <option value="property">物业费</option>
                <option value="parking">停车费</option>
              </select>
            </div>
            <div class="alert alert-info">
              <small>
                <strong>物业费：</strong>按房屋面积计算 (面积 × 2元/㎡)<br>
                <strong>停车费：</strong>每个车位 150元/月
              </small>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="button" class="btn btn-success" @click="handleGenerate" :disabled="generating">
              <span v-if="generating" class="spinner-border spinner-border-sm me-1"></span>
              生成账单
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="modal fade" ref="payModalRef" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">账单缴费</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="mb-3">
              <label class="form-label">账单号</label>
              <input type="text" class="form-control" :value="currentBill?.bill_no" disabled>
            </div>
            <div class="mb-3">
              <label class="form-label">待缴金额</label>
              <div class="input-group">
                <span class="input-group-text">¥</span>
                <input type="text" class="form-control" :value="currentBill?.unpaid_amount" disabled>
              </div>
            </div>
            <div class="mb-3">
              <label class="form-label">缴费金额</label>
              <div class="input-group">
                <span class="input-group-text">¥</span>
                <input type="number" step="0.01" class="form-control" v-model.number="payForm.amount" :max="currentBill?.unpaid_amount">
              </div>
            </div>
            <div class="mb-3">
              <label class="form-label">支付方式</label>
              <select class="form-select" v-model="payForm.payment_method">
                <option value="cash">现金</option>
                <option value="wechat">微信支付</option>
                <option value="alipay">支付宝</option>
                <option value="bank">银行转账</option>
              </select>
            </div>
            <div class="mb-3">
              <label class="form-label">备注</label>
              <textarea class="form-control" rows="2" v-model="payForm.remark"></textarea>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="button" class="btn btn-success" @click="handlePay" :disabled="paying">
              <span v-if="paying" class="spinner-border spinner-border-sm me-1"></span>
              确认缴费
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="modal fade" ref="detailModalRef" tabindex="-1">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">账单详情</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body" v-if="currentBill">
            <div class="row mb-3">
              <div class="col-md-4">
                <strong>账单号：</strong>{{ currentBill.bill_no }}
              </div>
              <div class="col-md-4">
                <strong>账单类型：</strong>{{ getBillTypeText(currentBill.bill_type) }}
              </div>
              <div class="col-md-4">
                <strong>账单月份：</strong>{{ currentBill.billing_month }}
              </div>
            </div>
            <div class="row mb-3">
              <div class="col-md-4">
                <strong>业主：</strong>{{ currentBill.owner_name || '-' }}
              </div>
              <div class="col-md-4">
                <strong>房屋：</strong>{{ currentBill.house_address || '-' }}
              </div>
              <div class="col-md-4">
                <strong>车位：</strong>{{ currentBill.parking_no || '-' }}
              </div>
            </div>
            <div class="row mb-3">
              <div class="col-md-3">
                <strong>账单金额：</strong>¥{{ currentBill.amount }}
              </div>
              <div class="col-md-3">
                <strong>已缴金额：</strong>¥{{ currentBill.paid_amount }}
              </div>
              <div class="col-md-3">
                <strong>待缴金额：</strong>¥{{ currentBill.unpaid_amount }}
              </div>
              <div class="col-md-3">
                <strong>状态：</strong>
                <span :class="getBillStatusClass(currentBill.status)">
                  {{ getBillStatusText(currentBill.status) }}
                </span>
              </div>
            </div>
            
            <div v-if="currentBill.payments?.length > 0" class="mt-4">
              <h6 class="border-bottom pb-2 mb-3">缴费记录</h6>
              <table class="table table-sm">
                <thead>
                  <tr>
                    <th>缴费单号</th>
                    <th>金额</th>
                    <th>支付方式</th>
                    <th>支付日期</th>
                    <th>备注</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="p in currentBill.payments" :key="p.id">
                    <td><small>{{ p.payment_no }}</small></td>
                    <td>¥{{ p.amount }}</td>
                    <td>{{ getPaymentMethodText(p.payment_method) }}</td>
                    <td>{{ p.payment_date }}</td>
                    <td>{{ p.remark || '-' }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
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

const list = ref([])
const total = ref(0)
const currentPage = ref(1)
const pages = ref(1)
const loading = ref(false)
const generating = ref(false)
const paying = ref(false)

const showGenerateModal = ref(false)
const generateModalRef = ref(null)
const payModalRef = ref(null)
const detailModalRef = ref(null)

let generateModal = null
let payModal = null
let detailModal = null

const searchParams = reactive({
  bill_type: '',
  status: '',
  billing_month: ''
})

const generateForm = reactive({
  billing_month: '',
  bill_type: 'property'
})

const payForm = reactive({
  amount: 0,
  payment_method: 'cash',
  remark: ''
})

const currentBill = ref(null)

function getBillTypeText(type) {
  const texts = {
    property: '物业费',
    parking: '停车费',
    water: '水费',
    electricity: '电费',
    other: '其他'
  }
  return texts[type] || type
}

function getBillStatusClass(status) {
  const classes = {
    pending: 'badge bg-danger',
    partial: 'badge bg-warning',
    paid: 'badge bg-success'
  }
  return classes[status] || 'badge bg-secondary'
}

function getBillStatusText(status) {
  const texts = {
    pending: '待缴费',
    partial: '部分缴费',
    paid: '已缴费'
  }
  return texts[status] || status
}

function getPaymentMethodText(method) {
  const texts = {
    cash: '现金',
    wechat: '微信支付',
    alipay: '支付宝',
    bank: '银行转账'
  }
  return texts[method] || method
}

async function fetchData() {
  try {
    const params = {
      page: currentPage.value,
      per_page: 10,
      ...searchParams
    }
    const response = await api.get('/bills', { params })
    list.value = response.data.items
    total.value = response.data.total
    pages.value = response.data.pages
  } catch (error) {
    console.error('Failed to fetch bills:', error)
  }
}

function resetSearch() {
  searchParams.bill_type = ''
  searchParams.status = ''
  searchParams.billing_month = ''
  currentPage.value = 1
  fetchData()
}

function changePage(page) {
  if (page < 1 || page > pages.value) return
  currentPage.value = page
  fetchData()
}

function openModal() {
  alert('请使用"批量生成账单"功能或直接修改代码添加单个账单')
}

async function handleGenerate() {
  if (!generateForm.billing_month) {
    alert('请选择账单月份')
    return
  }
  
  generating.value = true
  try {
    await api.post('/bills/generate', generateForm)
    generateModal.hide()
    fetchData()
    alert('账单生成成功')
  } catch (error) {
    alert(error.response?.data?.message || '生成失败')
  } finally {
    generating.value = false
  }
}

function openPayModal(bill) {
  currentBill.value = bill
  payForm.amount = bill.unpaid_amount
  payForm.payment_method = 'cash'
  payForm.remark = ''
  
  if (!payModal) {
    payModal = new bootstrap.Modal(payModalRef.value)
  }
  payModal.show()
}

async function handlePay() {
  if (payForm.amount <= 0) {
    alert('请输入有效金额')
    return
  }
  
  paying.value = true
  try {
    await api.post(`/bills/${currentBill.value.id}/pay`, payForm)
    payModal.hide()
    fetchData()
    alert('缴费成功')
  } catch (error) {
    alert(error.response?.data?.message || '缴费失败')
  } finally {
    paying.value = false
  }
}

async function viewDetail(bill) {
  try {
    const response = await api.get(`/bills/${bill.id}`)
    currentBill.value = response.data
    
    if (!detailModal) {
      detailModal = new bootstrap.Modal(detailModalRef.value)
    }
    detailModal.show()
  } catch (error) {
    alert('获取详情失败')
  }
}

function handleDelete(item) {
  if (!confirm('确定要删除该账单吗？')) return
  api.delete(`/bills/${item.id}`).then(() => {
    fetchData()
  }).catch(error => {
    alert(error.response?.data?.message || '删除失败')
  })
}

onMounted(() => {
  fetchData()
})
</script>

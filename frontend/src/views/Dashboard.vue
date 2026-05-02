<template>
  <div>
    <h1 class="h3 mb-4">仪表盘</h1>

    <div class="row g-3 mb-4">
      <div class="col-6 col-md-3">
        <div class="card text-white bg-primary">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h5 class="card-title mb-0">{{ summary.owner?.total || 0 }}</h5>
                <p class="card-text mb-0">业主总数</p>
              </div>
              <i class="bi bi-people" style="font-size: 2rem; opacity: 0.7;"></i>
            </div>
          </div>
        </div>
      </div>
      <div class="col-6 col-md-3">
        <div class="card text-white bg-success">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h5 class="card-title mb-0">{{ summary.house?.total || 0 }}</h5>
                <p class="card-text mb-0">房屋总数</p>
              </div>
              <i class="bi bi-house-door" style="font-size: 2rem; opacity: 0.7;"></i>
            </div>
          </div>
        </div>
      </div>
      <div class="col-6 col-md-3">
        <div class="card text-white bg-warning">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h5 class="card-title mb-0">¥{{ summary.bill?.total_amount || 0 }}</h5>
                <p class="card-text mb-0">应收金额</p>
              </div>
              <i class="bi bi-cash-stack" style="font-size: 2rem; opacity: 0.7;"></i>
            </div>
          </div>
        </div>
      </div>
      <div class="col-6 col-md-3">
        <div class="card text-white bg-danger">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h5 class="card-title mb-0">{{ summary.work_order?.pending || 0 }}</h5>
                <p class="card-text mb-0">待处理工单</p>
              </div>
              <i class="bi bi-wrench-adjustable" style="font-size: 2rem; opacity: 0.7;"></i>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="row g-4">
      <div class="col-lg-8">
        <div class="card">
          <div class="card-header">
            <h5 class="mb-0">收费统计</h5>
          </div>
          <div class="card-body">
            <Bar :data="chartData" :options="chartOptions" />
          </div>
        </div>
      </div>
      <div class="col-lg-4">
        <div class="card">
          <div class="card-header">
            <h5 class="mb-0">最新公告</h5>
          </div>
          <div class="card-body p-0">
            <div class="list-group list-group-flush">
              <a 
                v-for="notice in recentNotices" 
                :key="notice.id"
                class="list-group-item list-group-item-action"
              >
                <div class="d-flex justify-content-between align-items-start">
                  <div>
                    <h6 class="mb-1">{{ notice.title }}</h6>
                    <small class="text-muted">{{ formatDate(notice.created_at) }}</small>
                  </div>
                  <span v-if="notice.is_top" class="badge bg-danger">置顶</span>
                </div>
              </a>
              <div v-if="recentNotices.length === 0" class="text-center py-4 text-muted">
                暂无公告
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="row g-4 mt-4">
      <div class="col-lg-6">
        <div class="card">
          <div class="card-header d-flex justify-content-between align-items-center">
            <h5 class="mb-0">最新工单</h5>
            <router-link to="/work-orders" class="btn btn-sm btn-outline-primary">查看全部</router-link>
          </div>
          <div class="card-body p-0">
            <table class="table table-hover mb-0">
              <thead>
                <tr>
                  <th>工单号</th>
                  <th>标题</th>
                  <th>状态</th>
                  <th>优先级</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="order in recentOrders" :key="order.id">
                  <td><small>{{ order.order_no }}</small></td>
                  <td>{{ order.title }}</td>
                  <td>
                    <span :class="getOrderStatusClass(order.status)">
                      {{ getOrderStatusText(order.status) }}
                    </span>
                  </td>
                  <td>
                    <span :class="getPriorityClass(order.priority)">
                      {{ order.priority }}
                    </span>
                  </td>
                </tr>
                <tr v-if="recentOrders.length === 0">
                  <td colspan="4" class="text-center text-muted">暂无工单</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
      <div class="col-lg-6">
        <div class="card">
          <div class="card-header d-flex justify-content-between align-items-center">
            <h5 class="mb-0">今日访客</h5>
            <router-link to="/visitors" class="btn btn-sm btn-outline-primary">查看全部</router-link>
          </div>
          <div class="card-body p-0">
            <table class="table table-hover mb-0">
              <thead>
                <tr>
                  <th>访客</th>
                  <th>被访人</th>
                  <th>状态</th>
                  <th>到访时间</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="visitor in recentVisitors" :key="visitor.id">
                  <td>{{ visitor.visitor_name }}</td>
                  <td>{{ visitor.visited_owner_name || '-' }}</td>
                  <td>
                    <span :class="visitor.status === 'visiting' ? 'badge bg-success' : 'badge bg-secondary'">
                      {{ visitor.status === 'visiting' ? '访问中' : '已离开' }}
                    </span>
                  </td>
                  <td><small>{{ visitor.start_time }}</small></td>
                </tr>
                <tr v-if="recentVisitors.length === 0">
                  <td colspan="4" class="text-center text-muted">暂无访客记录</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Bar } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'
import api from '@/utils/api'
import dayjs from 'dayjs'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

const summary = ref({})
const billStats = ref([])
const recentNotices = ref([])
const recentOrders = ref([])
const recentVisitors = ref([])

const chartData = ref({
  labels: [],
  datasets: [
    {
      label: '应收金额',
      data: [],
      backgroundColor: 'rgba(54, 162, 235, 0.5)',
      borderColor: 'rgba(54, 162, 235, 1)',
      borderWidth: 1
    },
    {
      label: '实收金额',
      data: [],
      backgroundColor: 'rgba(75, 192, 192, 0.5)',
      borderColor: 'rgba(75, 192, 192, 1)',
      borderWidth: 1
    }
  ]
})

const chartOptions = {
  responsive: true,
  plugins: {
    legend: {
      position: 'top'
    }
  }
}

function formatDate(dateStr) {
  return dayjs(dateStr).format('YYYY-MM-DD HH:mm')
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
    high: 'badge bg-warning',
    normal: 'badge bg-secondary',
    low: 'badge bg-info'
  }
  return classes[priority] || 'badge bg-secondary'
}

async function fetchData() {
  try {
    const [summaryRes, billRes, noticesRes, ordersRes, visitorsRes] = await Promise.all([
      api.get('/dashboard/summary'),
      api.get('/dashboard/bill-stats'),
      api.get('/dashboard/recent-notices'),
      api.get('/dashboard/recent-orders'),
      api.get('/dashboard/recent-visitors')
    ])
    
    summary.value = summaryRes.data
    billStats.value = billRes.data
    recentNotices.value = noticesRes.data
    recentOrders.value = ordersRes.data
    recentVisitors.value = visitorsRes.data
    
    chartData.value.labels = billStats.value.map(item => item.month)
    chartData.value.datasets[0].data = billStats.value.map(item => item.total_amount)
    chartData.value.datasets[1].data = billStats.value.map(item => item.total_paid)
  } catch (error) {
    console.error('Failed to fetch dashboard data:', error)
  }
}

onMounted(() => {
  fetchData()
})
</script>

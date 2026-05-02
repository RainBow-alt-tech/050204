<template>
  <div class="container-fluid">
    <div class="d-flex justify-content-between flex-wrap flex-md-nowrap align-items-center pt-3 pb-2 mb-3 border-bottom">
      <h1 class="h2">个人中心</h1>
    </div>

    <div class="row">
      <div class="col-lg-6 mb-4">
        <div class="card">
          <div class="card-header">
            <i class="bi bi-person-circle me-2"></i>个人信息
          </div>
          <div class="card-body">
            <div class="text-center mb-4">
              <div class="bg-primary text-white rounded-circle d-inline-flex align-items-center justify-content-center" 
                   style="width: 80px; height: 80px; font-size: 32px;">
                <i class="bi bi-person"></i>
              </div>
              <h5 class="mt-3">{{ userInfo.real_name }}</h5>
              <p class="text-muted">{{ userInfo.role_name }}</p>
            </div>
            <table class="table table-borderless">
              <tbody>
                <tr>
                  <th style="width: 100px;">用户名：</th>
                  <td>{{ userInfo.username }}</td>
                </tr>
                <tr>
                  <th>姓名：</th>
                  <td>{{ userInfo.real_name }}</td>
                </tr>
                <tr>
                  <th>手机：</th>
                  <td>{{ userInfo.phone || '未设置' }}</td>
                </tr>
                <tr>
                  <th>邮箱：</th>
                  <td>{{ userInfo.email || '未设置' }}</td>
                </tr>
                <tr>
                  <th>状态：</th>
                  <td>
                    <span class="badge" :class="userInfo.status === 'active' ? 'bg-success' : 'bg-danger'">
                      {{ userInfo.status === 'active' ? '正常' : '禁用' }}
                    </span>
                  </td>
                </tr>
                <tr>
                  <th>创建时间：</th>
                  <td>{{ formatDate(userInfo.created_at) }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="col-lg-6 mb-4">
        <div class="card">
          <div class="card-header">
            <i class="bi bi-key me-2"></i>修改密码
          </div>
          <div class="card-body">
            <form @submit.prevent="handleChangePassword">
              <div class="mb-3">
                <label class="form-label">当前密码</label>
                <input type="password" class="form-control" v-model="passwordForm.old_password" 
                       placeholder="请输入当前密码" required>
              </div>
              <div class="mb-3">
                <label class="form-label">新密码</label>
                <input type="password" class="form-control" v-model="passwordForm.new_password" 
                       placeholder="请输入新密码（至少6位）" required minlength="6">
              </div>
              <div class="mb-3">
                <label class="form-label">确认新密码</label>
                <input type="password" class="form-control" v-model="passwordForm.confirm_password" 
                       placeholder="请再次输入新密码" required>
              </div>
              <div class="d-grid">
                <button type="submit" class="btn btn-primary" :disabled="loading">
                  <span v-if="loading" class="spinner-border spinner-border-sm me-2" role="status"></span>
                  {{ loading ? '提交中...' : '修改密码' }}
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import api from '@/utils/api'

const authStore = useAuthStore()
const userInfo = ref({})
const loading = ref(false)
const passwordForm = ref({
  old_password: '',
  new_password: '',
  confirm_password: ''
})

async function fetchUserInfo() {
  try {
    const response = await api.get('/auth/me')
    userInfo.value = response.data
  } catch (error) {
    console.error('获取用户信息失败:', error)
  }
}

function formatDate(dateStr) {
  if (!dateStr) return '-'
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

async function handleChangePassword() {
  if (passwordForm.value.new_password !== passwordForm.value.confirm_password) {
    alert('两次输入的新密码不一致！')
    return
  }

  if (passwordForm.value.new_password.length < 6) {
    alert('新密码长度至少6位！')
    return
  }

  loading.value = true
  try {
    await api.post('/auth/change-password', {
      old_password: passwordForm.value.old_password,
      new_password: passwordForm.value.new_password
    })
    alert('密码修改成功！')
    passwordForm.value = {
      old_password: '',
      new_password: '',
      confirm_password: ''
    }
  } catch (error) {
    alert(error.response?.data?.message || '密码修改失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  if (authStore.user) {
    userInfo.value = authStore.user
  }
  fetchUserInfo()
})
</script>

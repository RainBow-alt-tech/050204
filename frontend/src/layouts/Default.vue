<template>
  <div>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary fixed-top">
      <div class="container-fluid">
        <button 
          class="navbar-toggler d-md-none" 
          type="button"
          @click="appStore.toggleSidebar"
        >
          <span class="navbar-toggler-icon"></span>
        </button>
        <a class="navbar-brand" href="#">
          <i class="bi bi-building me-2"></i>物业管理平台
        </a>
        <div class="collapse navbar-collapse">
          <ul class="navbar-nav ms-auto">
            <li class="nav-item dropdown">
              <a class="nav-link dropdown-toggle" href="#" id="userDropdown" role="button" data-bs-toggle="dropdown">
                <i class="bi bi-person-circle me-1"></i>{{ authStore.user?.real_name }}
                <span 
                  v-if="authStore.roleName" 
                  class="badge bg-light text-primary ms-2"
                >{{ authStore.roleName }}</span>
              </a>
              <ul class="dropdown-menu dropdown-menu-end">
                <li><router-link class="dropdown-item" to="/profile">
                  <i class="bi bi-person-gear me-1"></i>个人中心
                </router-link></li>
                <li><hr class="dropdown-divider"></li>
                <li><a class="dropdown-item" href="#" @click.prevent="handleLogout">
                  <i class="bi bi-box-arrow-right me-1"></i>退出登录
                </a></li>
              </ul>
            </li>
          </ul>
        </div>
      </div>
    </nav>

    <div class="container-fluid">
      <div class="row">
        <nav 
          class="col-md-3 col-lg-2 d-md-block bg-light sidebar"
          :class="{ 'd-none': !appStore.sidebarOpen }"
        >
          <div class="sidebar-sticky pt-3">
            <ul class="nav flex-column nav-sidebar">
              <li class="nav-item" v-for="menu in filteredMenus" :key="menu.path">
                <router-link 
                  class="nav-link" 
                  :class="{ active: isActive(menu.path) }" 
                  :to="menu.path"
                  @click="handleMenuClick"
                >
                  <i :class="menu.icon"></i>
                  <span>{{ menu.label }}</span>
                </router-link>
              </li>
            </ul>
          </div>
        </nav>

        <main class="col-md-9 ms-sm-auto col-lg-10 px-md-4 main-content">
          <router-view v-slot="{ Component }">
            <transition name="fade" mode="out-in">
              <component :is="Component" />
            </transition>
          </router-view>
        </main>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useAppStore } from '@/stores/app'
import { menuConfig, filterMenus } from '@/utils/constants'
import api from '@/utils/api'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const appStore = useAppStore()

const filteredMenus = computed(() => {
  return filterMenus(menuConfig, authStore.permissions, authStore.isAdmin)
})

function isActive(path) {
  if (path === '/') {
    return route.path === '/'
  }
  return route.path.startsWith(path)
}

function handleMenuClick() {
  if (window.innerWidth < 768) {
    appStore.sidebarOpen = false
  }
}

async function fetchPermissions() {
  try {
    const response = await api.get('/auth/permissions')
    if (response.data.data) {
      authStore.permissions = response.data.data.permissions
      localStorage.setItem('permissions', JSON.stringify(response.data.data.permissions))
    }
  } catch (error) {
    console.error('获取权限失败:', error)
  }
}

async function handleLogout() {
  authStore.logout()
  router.push('/login')
  appStore.showSuccess('已退出登录')
}

onMounted(() => {
  if (authStore.isAuthenticated && authStore.permissions.length === 0) {
    fetchPermissions()
  }
})
</script>

<style scoped>
.navbar-toggler {
  border: none;
  padding: 0.5rem;
}

.navbar-toggler:focus {
  box-shadow: none;
}

.d-md-none {
  display: none;
}

@media (max-width: 767.98px) {
  .d-md-none {
    display: block;
  }
  
  .sidebar {
    position: fixed;
    top: 56px;
    left: -100%;
    width: 260px;
    height: calc(100vh - 56px);
    transition: left 0.3s ease;
    z-index: 999;
  }
  
  .sidebar:not(.d-none) {
    left: 0;
  }
  
  .main-content {
    margin-left: 0 !important;
    padding-left: 16px;
    padding-right: 16px;
  }
}
</style>

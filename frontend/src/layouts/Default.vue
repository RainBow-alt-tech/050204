<template>
  <div>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary fixed-top">
      <div class="container-fluid">
        <a class="navbar-brand" href="#">
          <i class="bi bi-building me-2"></i>物业管理平台
        </a>
        <div class="collapse navbar-collapse">
          <ul class="navbar-nav ms-auto">
            <li class="nav-item dropdown">
              <a class="nav-link dropdown-toggle" href="#" id="userDropdown" role="button" data-bs-toggle="dropdown">
                <i class="bi bi-person-circle me-1"></i>{{ authStore.user?.real_name }}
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
        <nav class="col-md-3 col-lg-2 d-md-block bg-light sidebar collapse">
          <div class="sidebar-sticky pt-3">
            <ul class="nav flex-column">
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path === '/' }" to="/">
                  <i class="bi bi-speedometer2"></i> 仪表盘
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/owners') }" to="/owners">
                  <i class="bi bi-people"></i> 业主管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/houses') }" to="/houses">
                  <i class="bi bi-house-door"></i> 房屋管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/parking') }" to="/parking-spaces">
                  <i class="bi bi-car-front"></i> 车位管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/bills') }" to="/bills">
                  <i class="bi bi-receipt"></i> 费用管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/work') }" to="/work-orders">
                  <i class="bi bi-wrench-adjustable"></i> 工单管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/notices') }" to="/notices">
                  <i class="bi bi-megaphone"></i> 公告管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/visitors') }" to="/visitors">
                  <i class="bi bi-person-badge"></i> 访客管理
                </router-link>
              </li>
              <li class="nav-item">
                <router-link class="nav-link" :class="{ active: $route.path.startsWith('/users') }" to="/users">
                  <i class="bi bi-person-gear"></i> 系统用户
                </router-link>
              </li>
            </ul>
          </div>
        </nav>

        <main class="col-md-9 ms-sm-auto col-lg-10 px-md-4 main-content">
          <router-view />
        </main>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

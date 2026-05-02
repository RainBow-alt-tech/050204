import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { menuConfig, hasPermission } from '@/utils/constants'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { requiresAuth: false, title: '登录' }
  },
  {
    path: '/',
    component: () => import('@/layouts/Default.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '仪表盘', permission: 'dashboard:read' }
      },
      {
        path: 'owners',
        name: 'Owners',
        component: () => import('@/views/owners/Index.vue'),
        meta: { title: '业主管理', permission: 'owner:read' }
      },
      {
        path: 'houses',
        name: 'Houses',
        component: () => import('@/views/houses/Index.vue'),
        meta: { title: '房屋管理', permission: 'house:read' }
      },
      {
        path: 'parking-spaces',
        name: 'ParkingSpaces',
        component: () => import('@/views/parking-spaces/Index.vue'),
        meta: { title: '车位管理', permission: 'parking:read' }
      },
      {
        path: 'bills',
        name: 'Bills',
        component: () => import('@/views/bills/Index.vue'),
        meta: { title: '费用管理', permission: 'bill:read' }
      },
      {
        path: 'work-orders',
        name: 'WorkOrders',
        component: () => import('@/views/work-orders/Index.vue'),
        meta: { title: '工单管理', permission: 'workorder:read' }
      },
      {
        path: 'notices',
        name: 'Notices',
        component: () => import('@/views/notices/Index.vue'),
        meta: { title: '公告管理', permission: 'notice:read' }
      },
      {
        path: 'visitors',
        name: 'Visitors',
        component: () => import('@/views/visitors/Index.vue'),
        meta: { title: '访客管理', permission: 'visitor:read' }
      },
      {
        path: 'users',
        name: 'Users',
        component: () => import('@/views/users/Index.vue'),
        meta: { title: '系统用户', permission: 'user:read', adminOnly: true }
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/Profile.vue'),
        meta: { title: '个人中心' }
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore()
  const isAuthenticated = authStore.isAuthenticated

  document.title = to.meta.title ? `${to.meta.title} - 物业管理平台' : '物业管理平台'

  if (to.meta.requiresAuth !== false && !isAuthenticated) {
    next({ path: '/login', query: { redirect: to.fullPath } })
    return
  }

  if (to.path === '/login' && isAuthenticated) {
    next('/')
    return
  }

  if (to.meta.adminOnly && !authStore.isAdmin) {
    next('/403')
    return
  }

  if (to.meta.permission && isAuthenticated) {
    const hasAccess = authStore.hasPermission(to.meta.permission)
    if (!hasAccess) {
      next('/403')
      return
    }
  }

  next()
})

router.afterEach(() => {
  window.scrollTo({ top: 0, behavior: 'smooth' })
})

export default router

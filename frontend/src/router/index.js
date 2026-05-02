import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    component: () => import('@/layouts/Default.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue')
      },
      {
        path: 'owners',
        name: 'Owners',
        component: () => import('@/views/owners/Index.vue')
      },
      {
        path: 'houses',
        name: 'Houses',
        component: () => import('@/views/houses/Index.vue')
      },
      {
        path: 'parking-spaces',
        name: 'ParkingSpaces',
        component: () => import('@/views/parking-spaces/Index.vue')
      },
      {
        path: 'bills',
        name: 'Bills',
        component: () => import('@/views/bills/Index.vue')
      },
      {
        path: 'work-orders',
        name: 'WorkOrders',
        component: () => import('@/views/work-orders/Index.vue')
      },
      {
        path: 'notices',
        name: 'Notices',
        component: () => import('@/views/notices/Index.vue')
      },
      {
        path: 'visitors',
        name: 'Visitors',
        component: () => import('@/views/visitors/Index.vue')
      },
      {
        path: 'users',
        name: 'Users',
        component: () => import('@/views/users/Index.vue')
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/Profile.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  const isAuthenticated = authStore.isAuthenticated

  if (to.meta.requiresAuth && !isAuthenticated) {
    next('/login')
  } else if (to.path === '/login' && isAuthenticated) {
    next('/')
  } else {
    next()
  }
})

export default router

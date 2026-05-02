export const menuConfig = [
  {
    path: '/',
    name: 'Dashboard',
    label: '仪表盘',
    icon: 'bi bi-speedometer2',
    permission: 'dashboard:read',
    children: []
  },
  {
    path: '/owners',
    name: 'Owners',
    label: '业主管理',
    icon: 'bi bi-people',
    permission: 'owner:read',
    children: []
  },
  {
    path: '/houses',
    name: 'Houses',
    label: '房屋管理',
    icon: 'bi bi-house-door',
    permission: 'house:read',
    children: []
  },
  {
    path: '/parking-spaces',
    name: 'ParkingSpaces',
    label: '车位管理',
    icon: 'bi bi-car-front',
    permission: 'parking:read',
    children: []
  },
  {
    path: '/bills',
    name: 'Bills',
    label: '费用管理',
    icon: 'bi bi-receipt',
    permission: 'bill:read',
    children: []
  },
  {
    path: '/work-orders',
    name: 'WorkOrders',
    label: '工单管理',
    icon: 'bi bi-wrench-adjustable',
    permission: 'workorder:read',
    children: []
  },
  {
    path: '/notices',
    name: 'Notices',
    label: '公告管理',
    icon: 'bi bi-megaphone',
    permission: 'notice:read',
    children: []
  },
  {
    path: '/visitors',
    name: 'Visitors',
    label: '访客管理',
    icon: 'bi bi-person-badge',
    permission: 'visitor:read',
    children: []
  },
  {
    path: '/users',
    name: 'Users',
    label: '系统用户',
    icon: 'bi bi-person-gear',
    permission: 'user:read',
    adminOnly: true,
    children: []
  }
]

export function filterMenus(menus, permissions, isAdmin) {
  return menus.filter(menu => {
    if (menu.adminOnly && !isAdmin) {
      return false
    }
    
    if (menu.permission) {
      if (isAdmin) {
        return true
      }
      return permissions.includes(menu.permission)
    }
    
    return true
  })
}

export function hasPermission(permission, permissions, isAdmin) {
  if (isAdmin) {
    return true
  }
  
  if (!permission) {
    return true
  }
  
  return permissions.includes(permission)
}

export const statusMaps = {
  userStatus: {
    active: { label: '正常', class: 'bg-success' },
    inactive: { label: '禁用', class: 'bg-danger' }
  },
  ownerStatus: {
    active: { label: '正常', class: 'bg-success' },
    inactive: { label: '迁出', class: 'bg-secondary' }
  },
  houseStatus: {
    occupied: { label: '已入住', class: 'bg-success' },
    vacant: { label: '空置', class: 'bg-secondary' },
    rented: { label: '出租', class: 'bg-info' }
  },
  parkingStatus: {
    occupied: { label: '已使用', class: 'bg-success' },
    vacant: { label: '空闲', class: 'bg-secondary' }
  },
  billStatus: {
    pending: { label: '待缴费', class: 'bg-warning' },
    partial: { label: '部分缴费', class: 'bg-info' },
    paid: { label: '已缴费', class: 'bg-success' }
  },
  workOrderStatus: {
    pending: { label: '待分配', class: 'bg-secondary' },
    assigned: { label: '已分配', class: 'bg-info' },
    processing: { label: '处理中', class: 'bg-warning' },
    completed: { label: '已完成', class: 'bg-success' },
    cancelled: { label: '已取消', class: 'bg-secondary' }
  },
  workOrderPriority: {
    urgent: { label: '紧急', class: 'bg-danger' },
    high: { label: '高', class: 'bg-warning' },
    normal: { label: '普通', class: 'bg-secondary' },
    low: { label: '低', class: 'bg-info' }
  },
  workOrderType: {
    repair: '报修',
    complaint: '投诉',
    suggestion: '建议',
    service: '服务',
    other: '其他'
  },
  noticeType: {
    announcement: '公告',
    notice: '通知',
    warning: '警示'
  },
  visitorStatus: {
    visiting: { label: '访问中', class: 'bg-success' },
    left: { label: '已离开', class: 'bg-secondary' }
  },
  billType: {
    property: '物业费',
    water: '水费',
    electricity: '电费',
    gas: '燃气费',
    parking: '停车费',
    service: '服务费',
    other: '其他'
  }
}

export function getStatusLabel(status, mapKey) {
  const map = statusMaps[mapKey]
  if (!map) return status
  
  const config = map[status]
  if (!config) return status
  
  return typeof config === 'object' ? config.label : config
}

export function getStatusClass(status, mapKey) {
  const map = statusMaps[mapKey]
  if (!map) return 'bg-secondary'
  
  const config = map[status]
  if (!config) return 'bg-secondary'
  
  return typeof config === 'object' ? config.class : 'bg-secondary'
}

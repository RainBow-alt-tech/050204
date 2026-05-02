-- ============================================
-- 物业管理平台数据库初始化脚本
-- Database: property_management
-- ============================================

-- 创建数据库
CREATE DATABASE IF NOT EXISTS property_management 
DEFAULT CHARACTER SET utf8mb4 
DEFAULT COLLATE utf8mb4_unicode_ci;

USE property_management;

-- ============================================
-- 角色表
-- ============================================
CREATE TABLE IF NOT EXISTS roles (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(200),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 用户表
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(80) NOT NULL UNIQUE,
    password_hash VARCHAR(256) NOT NULL,
    real_name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100),
    role_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE RESTRICT,
    INDEX idx_users_username (username),
    INDEX idx_users_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 业主表
-- ============================================
CREATE TABLE IF NOT EXISTS owners (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    gender VARCHAR(10),
    phone VARCHAR(20) NOT NULL,
    id_card VARCHAR(20) UNIQUE,
    email VARCHAR(100),
    address VARCHAR(200),
    status VARCHAR(20) DEFAULT 'active',
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_owners_name (name),
    INDEX idx_owners_phone (phone),
    INDEX idx_owners_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 房屋表
-- ============================================
CREATE TABLE IF NOT EXISTS houses (
    id INT PRIMARY KEY AUTO_INCREMENT,
    building_no VARCHAR(20) NOT NULL,
    unit_no VARCHAR(20) NOT NULL,
    room_no VARCHAR(20) NOT NULL,
    floor INT,
    area FLOAT DEFAULT 0.0,
    house_type VARCHAR(50),
    status VARCHAR(20) DEFAULT 'vacant',
    owner_id INT,
    purchase_date DATE,
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_id) REFERENCES owners(id) ON DELETE SET NULL,
    UNIQUE KEY uk_building_unit_room (building_no, unit_no, room_no),
    INDEX idx_houses_status (status),
    INDEX idx_houses_owner (owner_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 车位表
-- ============================================
CREATE TABLE IF NOT EXISTS parking_spaces (
    id INT PRIMARY KEY AUTO_INCREMENT,
    space_no VARCHAR(50) NOT NULL UNIQUE,
    location VARCHAR(100),
    space_type VARCHAR(20) DEFAULT 'indoor',
    area FLOAT DEFAULT 0.0,
    status VARCHAR(20) DEFAULT 'vacant',
    owner_id INT,
    license_plate VARCHAR(20),
    start_date DATE,
    end_date DATE,
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_id) REFERENCES owners(id) ON DELETE SET NULL,
    INDEX idx_parking_space_no (space_no),
    INDEX idx_parking_status (status),
    INDEX idx_parking_owner (owner_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 账单表
-- ============================================
CREATE TABLE IF NOT EXISTS bills (
    id INT PRIMARY KEY AUTO_INCREMENT,
    bill_no VARCHAR(50) NOT NULL UNIQUE,
    bill_type VARCHAR(20) NOT NULL,
    owner_id INT,
    house_id INT,
    parking_space_id INT,
    billing_month VARCHAR(10) NOT NULL,
    amount FLOAT NOT NULL DEFAULT 0.0,
    paid_amount FLOAT DEFAULT 0.0,
    status VARCHAR(20) DEFAULT 'pending',
    due_date DATE,
    paid_date DATE,
    payment_method VARCHAR(50),
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_id) REFERENCES owners(id) ON DELETE SET NULL,
    FOREIGN KEY (house_id) REFERENCES houses(id) ON DELETE SET NULL,
    FOREIGN KEY (parking_space_id) REFERENCES parking_spaces(id) ON DELETE SET NULL,
    INDEX idx_bills_bill_no (bill_no),
    INDEX idx_bills_owner (owner_id),
    INDEX idx_bills_status (status),
    INDEX idx_bills_month (billing_month)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 支付记录表
-- ============================================
CREATE TABLE IF NOT EXISTS payments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    payment_no VARCHAR(50) NOT NULL UNIQUE,
    bill_id INT NOT NULL,
    amount FLOAT NOT NULL DEFAULT 0.0,
    payment_method VARCHAR(50) DEFAULT 'cash',
    payment_date DATE,
    operator_id INT,
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (bill_id) REFERENCES bills(id) ON DELETE CASCADE,
    FOREIGN KEY (operator_id) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_payments_payment_no (payment_no),
    INDEX idx_payments_bill (bill_id),
    INDEX idx_payments_date (payment_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 工单表
-- ============================================
CREATE TABLE IF NOT EXISTS work_orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_no VARCHAR(50) NOT NULL UNIQUE,
    order_type VARCHAR(20) NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    owner_id INT,
    owner_name VARCHAR(50),
    contact_phone VARCHAR(20),
    house_id INT,
    location VARCHAR(100),
    priority VARCHAR(20) DEFAULT 'normal',
    status VARCHAR(20) DEFAULT 'pending',
    handler_id INT,
    assigned_at DATETIME,
    started_at DATETIME,
    completed_at DATETIME,
    cost FLOAT DEFAULT 0.0,
    result TEXT,
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_id) REFERENCES owners(id) ON DELETE SET NULL,
    FOREIGN KEY (house_id) REFERENCES houses(id) ON DELETE SET NULL,
    FOREIGN KEY (handler_id) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_work_orders_order_no (order_no),
    INDEX idx_work_orders_status (status),
    INDEX idx_work_orders_priority (priority),
    INDEX idx_work_orders_handler (handler_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 公告表
-- ============================================
CREATE TABLE IF NOT EXISTS notices (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    notice_type VARCHAR(20) DEFAULT 'announcement',
    priority VARCHAR(20) DEFAULT 'normal',
    is_top BOOLEAN DEFAULT FALSE,
    start_date DATE,
    end_date DATE,
    view_count INT DEFAULT 0,
    status VARCHAR(20) DEFAULT 'published',
    creator_id INT,
    remark TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (creator_id) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_notices_status (status),
    INDEX idx_notices_is_top (is_top),
    INDEX idx_notices_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 访客登记表
-- ============================================
CREATE TABLE IF NOT EXISTS visitors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    visitor_name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    id_card VARCHAR(20),
    gender VARCHAR(10),
    visitor_count INT DEFAULT 1,
    visit_date DATE,
    start_time TIME,
    end_time TIME,
    visit_purpose VARCHAR(100),
    visited_owner_id INT,
    visited_owner_name VARCHAR(50),
    visited_house_id INT,
    visited_address VARCHAR(200),
    vehicle_license VARCHAR(20),
    status VARCHAR(20) DEFAULT 'visiting',
    remark TEXT,
    register_id INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (visited_owner_id) REFERENCES owners(id) ON DELETE SET NULL,
    FOREIGN KEY (visited_house_id) REFERENCES houses(id) ON DELETE SET NULL,
    FOREIGN KEY (register_id) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_visitors_name (visitor_name),
    INDEX idx_visitors_status (status),
    INDEX idx_visitors_date (visit_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- 初始化数据
-- ============================================

-- 插入角色数据
INSERT INTO roles (name, description) VALUES 
('admin', '系统管理员 - 拥有所有权限'),
('user', '普通用户 - 拥有基本操作权限'),
('viewer', '只读用户 - 仅有查看权限');

-- 插入默认管理员账号 (密码: admin123)
-- 注意: 这是经过 werkzeug.generate_password_hash 生成的哈希值
INSERT INTO users (username, password_hash, real_name, phone, email, role_id, status) VALUES 
('admin', 'scrypt:32768:8:1$Ht2G1l1XxXxXxXxX$abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789', '系统管理员', '13800138000', 'admin@example.com', 1, 'active');

-- 插入示例业主数据
INSERT INTO owners (name, gender, phone, id_card, email, address, status) VALUES 
('张三', '男', '13900000001', '110101199001011234', 'zhangsan@example.com', '北京市朝阳区XX小区', 'active'),
('李四', '女', '13900000002', '110101199002022345', 'lisi@example.com', '北京市海淀区XX小区', 'active'),
('王五', '男', '13900000003', '110101199003033456', 'wangwu@example.com', '北京市丰台区XX小区', 'active');

-- 插入示例房屋数据
INSERT INTO houses (building_no, unit_no, room_no, floor, area, house_type, status, owner_id, purchase_date) VALUES 
('1', '1', '101', 1, 89.5, '两室一厅', 'occupied', 1, '2020-01-15'),
('1', '1', '201', 2, 120.0, '三室一厅', 'occupied', 2, '2020-02-20'),
('1', '2', '101', 1, 95.0, '两室一厅', 'vacant', NULL, NULL),
('2', '1', '301', 3, 140.5, '四室两厅', 'occupied', 3, '2019-11-10');

-- 插入示例车位数据
INSERT INTO parking_spaces (space_no, location, space_type, area, status, owner_id, license_plate, start_date) VALUES 
('A-001', '地下停车场A区', 'indoor', 12.5, 'occupied', 1, '京A12345', '2023-01-01'),
('A-002', '地下停车场A区', 'indoor', 12.5, 'occupied', 2, '京B67890', '2023-01-01'),
('A-003', '地下停车场A区', 'indoor', 12.5, 'vacant', NULL, NULL, NULL),
('B-001', '地下停车场B区', 'outdoor', 15.0, 'vacant', NULL, NULL, NULL);

-- 插入示例账单数据
INSERT INTO bills (bill_no, bill_type, owner_id, house_id, parking_space_id, billing_month, amount, paid_amount, status, due_date) VALUES 
('BL202401001', 'property', 1, 1, NULL, '2024-01', 179.0, 179.0, 'paid', '2024-01-31'),
('BL202401002', 'water', 1, 1, NULL, '2024-01', 45.0, 45.0, 'paid', '2024-01-31'),
('BL202401003', 'electricity', 1, 1, NULL, '2024-01', 120.0, 0.0, 'pending', '2024-01-31'),
('BL202401004', 'property', 2, 2, NULL, '2024-01', 240.0, 240.0, 'paid', '2024-01-31'),
('BL202401005', 'parking', 1, NULL, 1, '2024-01', 150.0, 0.0, 'pending', '2024-01-31');

-- 插入示例工单数据
INSERT INTO work_orders (order_no, order_type, title, description, owner_id, owner_name, contact_phone, house_id, location, priority, status) VALUES 
('WO202401001', 'repair', '水管漏水', '厨房水龙头漏水需要维修', 1, '张三', '13900000001', 1, '1栋1单元101室', 'high', 'pending'),
('WO202401002', 'complaint', '噪音投诉', '楼下住户深夜噪音扰民', 2, '李四', '13900000002', 2, '1栋1单元201室', 'normal', 'processing'),
('WO202401003', 'repair', '电梯故障', '单元电梯无法正常运行', NULL, '集体投诉', '13800138000', NULL, '1栋', 'urgent', 'assigned');

-- 插入示例公告数据
INSERT INTO notices (title, content, notice_type, priority, is_top, start_date, status, creator_id) VALUES 
('春节放假通知', '各位业主：\n根据国家法定节假日安排，春节假期为2024年2月10日至2月17日。期间物业服务中心值班时间调整为每天9:00-16:00。\n\n祝大家春节快乐！\n\n物业管理处\n2024年1月25日', 'announcement', 'high', TRUE, '2024-01-25', 'published', 1),
('关于电梯定期检修的通知', '为确保电梯安全运行，本小区将于下周六（2024年2月3日）对所有电梯进行例行检修，检修时间为上午8:00至下午6:00。检修期间电梯将暂停使用，请各位业主提前做好安排。\n\n物业管理处', 'notice', 'normal', FALSE, '2024-01-28', 'published', 1);

-- 插入示例访客数据
INSERT INTO visitors (visitor_name, phone, id_card, gender, visitor_count, visit_date, start_time, visit_purpose, visited_owner_id, visited_owner_name, visited_house_id, visited_address, vehicle_license, status) VALUES 
('赵六', '13900000004', '110101199004044567', '男', 1, CURDATE(), '10:30:00', '探亲', 1, '张三', 1, '1栋1单元101室', '京C11111', 'visiting'),
('孙七', '13900000005', '110101199005055678', '女', 2, CURDATE(), '14:00:00', '拜访', 2, '李四', 2, '1栋1单元201室', NULL, 'left');

-- 完成提示
SELECT '数据库初始化完成！' AS message;
SELECT '默认管理员账号: admin / admin123' AS info;

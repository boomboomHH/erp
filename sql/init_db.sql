-- ============================================================
-- ERP 系统数据库初始化脚本 — MySQL 5.7+
-- 数据库名: erp_system
-- 8 模块 / 35+ 张表 / 含外键 + 索引
-- ============================================================

CREATE DATABASE IF NOT EXISTS erp_system DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_general_ci;
USE erp_system;

-- ==================== 模块1: 数据控制中心 ====================

DROP TABLE IF EXISTS approver;
DROP TABLE IF EXISTS approve_code;
DROP TABLE IF EXISTS fd_staff;
DROP TABLE IF EXISTS fd_dept;
DROP TABLE IF EXISTS factory;

-- 工厂表
CREATE TABLE factory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    factory_no VARCHAR(32) NOT NULL UNIQUE COMMENT '工厂编号',
    factory_name VARCHAR(128) NOT NULL COMMENT '工厂名称',
    factory_type VARCHAR(32) COMMENT '工厂类型',
    addr VARCHAR(256) COMMENT '地址',
    company_id VARCHAR(32) COMMENT '所属公司编号',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_factory_name (factory_name)
) COMMENT='工厂';

-- 部门表
CREATE TABLE fd_dept (
    id INT AUTO_INCREMENT PRIMARY KEY,
    dept_id VARCHAR(32) NOT NULL UNIQUE COMMENT '部门编号',
    dept_name VARCHAR(128) NOT NULL COMMENT '部门名称',
    dept_type VARCHAR(32) COMMENT '部门类型',
    parent_dept VARCHAR(32) COMMENT '上级部门',
    dept_man VARCHAR(64) COMMENT '部门主管',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_dept_name (dept_name)
) COMMENT='部门';

-- 员工表
CREATE TABLE fd_staff (
    id INT AUTO_INCREMENT PRIMARY KEY,
    staff_no VARCHAR(32) NOT NULL UNIQUE COMMENT '员工编号',
    staff_name VARCHAR(64) NOT NULL COMMENT '员工姓名',
    dept_id VARCHAR(32) COMMENT '所属部门',
    position VARCHAR(64) COMMENT '职位',
    staff_state VARCHAR(16) COMMENT '有效/无效',
    foreign key (dept_id) references fd_dept(dept_id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_staff_name (staff_name),
    INDEX idx_staff_dept (dept_id)
) COMMENT='员工';

-- 审批代码表
CREATE TABLE approve_code (
    id INT AUTO_INCREMENT PRIMARY KEY,
    approve_code_no VARCHAR(32) NOT NULL UNIQUE COMMENT '审批代码',
    approve_name VARCHAR(128) NOT NULL COMMENT '审批名称',
    approve_type VARCHAR(32) COMMENT '审批类型',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) COMMENT='审批代码';

-- 审批人员表
CREATE TABLE approver (
    id INT AUTO_INCREMENT PRIMARY KEY,
    approve_code_no VARCHAR(32) NOT NULL COMMENT '审批代码',
    approver_no VARCHAR(32) NOT NULL COMMENT '审批人编号',
    approver_name VARCHAR(64) COMMENT '审批人姓名',
    approve_order INT DEFAULT 1 COMMENT '审批顺序',
    FOREIGN KEY (approve_code_no) REFERENCES approve_code(approve_code_no),
    INDEX idx_approver_code (approve_code_no)
) COMMENT='审批人员';


-- ==================== 模块2: 货品控制系统 ====================

DROP TABLE IF EXISTS material_receipt;
DROP TABLE IF EXISTS purchase_order;
DROP TABLE IF EXISTS material_project;
DROP TABLE IF EXISTS warehouse;
DROP TABLE IF EXISTS supplier;

-- 供应商表
CREATE TABLE supplier (
    id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_no VARCHAR(32) NOT NULL UNIQUE COMMENT '供应商编号',
    supplier_name VARCHAR(128) NOT NULL COMMENT '供应商名称',
    supplier_type VARCHAR(32) COMMENT '供应商类型',
    contact VARCHAR(64) COMMENT '联系人',
    phone VARCHAR(32) COMMENT '电话',
    email VARCHAR(128) COMMENT '邮箱',
    addr VARCHAR(256) COMMENT '地址',
    is_active TINYINT(1) DEFAULT 1 COMMENT '有效状态',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_supplier_name (supplier_name)
) COMMENT='供应商';

-- 物料项目表
CREATE TABLE material_project (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mat_no VARCHAR(32) NOT NULL UNIQUE COMMENT '物料编码',
    mat_name VARCHAR(128) NOT NULL COMMENT '物料名称',
    speci_model VARCHAR(128) COMMENT '规格型号',
    category_no VARCHAR(32) COMMENT '类别编号',
    stock_unit_code VARCHAR(16) COMMENT '存货单位',
    product_price DECIMAL(18,4) COMMENT '计划价格',
    loss_rate DECIMAL(8,4) COMMENT '损耗率',
    is_mrp TINYINT(1) DEFAULT 0 COMMENT '是否MRP',
    is_active TINYINT(1) DEFAULT 1 COMMENT '有效状态',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_mat_name (mat_name),
    INDEX idx_mat_category (category_no)
) COMMENT='物料项目';

-- 标准采购单
CREATE TABLE purchase_order (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '采购单号',
    doc_status VARCHAR(16) DEFAULT '0' COMMENT '0未提交→600已完成',
    supplier_no VARCHAR(32) COMMENT '供应商编号',
    supplier_name VARCHAR(128) COMMENT '供应商名称',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    doc_date DATE COMMENT '单据日期',
    po_type VARCHAR(32) COMMENT '采购类型',
    currency VARCHAR(8) DEFAULT 'CNY' COMMENT '币别',
    total_tax_amount DECIMAL(18,4) COMMENT '含税金额合计',
    remark TEXT COMMENT '备注',
    FOREIGN KEY (supplier_no) REFERENCES supplier(supplier_no),
    INDEX idx_po_status (doc_status),
    INDEX idx_po_supplier (supplier_no)
) COMMENT='标准采购订单';

-- 仓库表
CREATE TABLE warehouse (
    id INT AUTO_INCREMENT PRIMARY KEY,
    warehouse_id VARCHAR(32) NOT NULL UNIQUE COMMENT '仓库编号',
    warehouse_name VARCHAR(128) NOT NULL COMMENT '仓库名称',
    factory_no VARCHAR(32) COMMENT '所属工厂',
    material_storehouse TINYINT(1) DEFAULT 0 COMMENT '材料仓标识',
    finished_warehouse TINYINT(1) DEFAULT 0 COMMENT '成品仓标识',
    mrp_calculation TINYINT(1) DEFAULT 0 COMMENT '是否纳入MRP计算',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) COMMENT='仓库';

-- 材料收货单
CREATE TABLE material_receipt (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '收货单号',
    supplier_no VARCHAR(32) COMMENT '供应商编号',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    doc_status VARCHAR(16) DEFAULT '0' COMMENT '单据状态',
    quantity_aggregated DECIMAL(18,4) COMMENT '数量合计',
    total_tax_amount DECIMAL(18,4) COMMENT '金额合计',
    doc_date DATE COMMENT '收货日期',
    FOREIGN KEY (supplier_no) REFERENCES supplier(supplier_no),
    INDEX idx_receipt_status (doc_status)
) COMMENT='材料收货单';


-- ==================== 模块3: 销售控制系统 ====================

DROP TABLE IF EXISTS shipping_plan_details;
DROP TABLE IF EXISTS packing;
DROP TABLE IF EXISTS delivery_plan;
DROP TABLE IF EXISTS sale_bill;
DROP TABLE IF EXISTS customer;

-- 客户表
CREATE TABLE customer (
    id INT AUTO_INCREMENT PRIMARY KEY,
    client_no VARCHAR(32) NOT NULL UNIQUE COMMENT '客户编号',
    cust_name VARCHAR(128) NOT NULL COMMENT '客户名称',
    cust_type VARCHAR(32) COMMENT '客户类型',
    contact VARCHAR(64) COMMENT '联系人',
    phone VARCHAR(32) COMMENT '电话',
    email VARCHAR(128) COMMENT '邮箱',
    currency VARCHAR(8) DEFAULT 'CNY' COMMENT '币别',
    is_active TINYINT(1) DEFAULT 1 COMMENT '有效状态',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_cust_name (cust_name)
) COMMENT='客户';

-- 销售订单
CREATE TABLE sale_bill (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '销售单号',
    doc_status VARCHAR(16) DEFAULT '0' COMMENT '单据状态',
    client_no VARCHAR(32) COMMENT '客户编号',
    cust_name VARCHAR(128) COMMENT '客户名称',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    currency VARCHAR(8) DEFAULT 'CNY' COMMENT '币别',
    total_tax_amount DECIMAL(18,4) COMMENT '含税金额合计',
    doc_date DATE COMMENT '订单日期',
    remark TEXT COMMENT '备注',
    FOREIGN KEY (client_no) REFERENCES customer(client_no),
    INDEX idx_sale_status (doc_status),
    INDEX idx_sale_cust (client_no)
) COMMENT='销售订单';

-- 出货计划
CREATE TABLE delivery_plan (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '计划单号',
    doc_status VARCHAR(16) DEFAULT '0' COMMENT '状态0→600已完成',
    client_no VARCHAR(32) COMMENT '客户编号',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    logistics_com VARCHAR(128) COMMENT '快递/物流公司',
    box_num INT DEFAULT 0 COMMENT '箱数',
    planned_date DATE COMMENT '计划出货日期',
    FOREIGN KEY (client_no) REFERENCES customer(client_no),
    INDEX idx_dp_status (doc_status)
) COMMENT='出货计划';

-- 装箱单
CREATE TABLE packing (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '装箱单号',
    client_no VARCHAR(32) COMMENT '客户编号',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    total_tax_amount DECIMAL(18,4) COMMENT '含税金额合计',
    bill_of_lading_no VARCHAR(64) COMMENT '提单号',
    customs_declaration_no VARCHAR(64) COMMENT '报关单号',
    FOREIGN KEY (client_no) REFERENCES customer(client_no),
    INDEX idx_packing_client (client_no)
) COMMENT='装箱单';

-- 出货计划明细
CREATE TABLE shipping_plan_details (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) COMMENT '计划单号',
    our_factory_no VARCHAR(32) COMMENT '本厂编号',
    customer_order VARCHAR(64) COMMENT '客户订单号',
    plan_num DECIMAL(18,4) COMMENT '计划数量',
    assigned_quantity DECIMAL(18,4) COMMENT '指派数量',
    order_type VARCHAR(16) COMMENT '订单类型',
    FOREIGN KEY (doc_code) REFERENCES delivery_plan(doc_code),
    INDEX idx_spd_doc (doc_code)
) COMMENT='出货计划明细';


-- ==================== 模块4: 智能工程系统 ====================

DROP TABLE IF EXISTS product_component;
DROP TABLE IF EXISTS engineering_parameter;
DROP TABLE IF EXISTS product_model_manage;
DROP TABLE IF EXISTS product_type;
DROP TABLE IF EXISTS product_group;

-- 产品分组
CREATE TABLE product_group (
    id INT AUTO_INCREMENT PRIMARY KEY,
    group_no VARCHAR(32) NOT NULL UNIQUE COMMENT '分组编号',
    group_name VARCHAR(128) NOT NULL COMMENT '分组名称',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) COMMENT='产品分组';

-- 产品类型
CREATE TABLE product_type (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type_no VARCHAR(32) NOT NULL UNIQUE COMMENT '类型编号',
    type_name VARCHAR(128) NOT NULL COMMENT '类型名称',
    parent_type VARCHAR(32) COMMENT '上级类型编号',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) COMMENT='产品类型';

-- 产品型号管理
CREATE TABLE product_model_manage (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_no VARCHAR(32) NOT NULL UNIQUE COMMENT '产品编号',
    product_name VARCHAR(128) NOT NULL COMMENT '产品名称',
    client_no VARCHAR(32) COMMENT '客户编号',
    our_factory_no VARCHAR(32) COMMENT '本厂编号',
    version VARCHAR(16) COMMENT '版本',
    product_type_no VARCHAR(32) COMMENT '类型编号',
    product_group_no VARCHAR(32) COMMENT '分组编号',
    is_active TINYINT(1) DEFAULT 1 COMMENT '有效状态',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_product_name (product_name)
) COMMENT='产品型号管理';

-- 产品部件 (BOM)
CREATE TABLE product_component (
    id INT AUTO_INCREMENT PRIMARY KEY,
    plugin_no VARCHAR(32) NOT NULL UNIQUE COMMENT '部件编号',
    product_description VARCHAR(256) COMMENT '部件描述',
    client_no VARCHAR(32) COMMENT '客户编号',
    our_factory_no VARCHAR(32) COMMENT '本厂编号',
    customer_model VARCHAR(128) COMMENT '客户型号',
    product_no VARCHAR(32) COMMENT '所属产品编号',
    relation_procedure VARCHAR(32) COMMENT '关联工序',
    FOREIGN KEY (product_no) REFERENCES product_model_manage(product_no),
    INDEX idx_pc_product (product_no)
) COMMENT='产品部件BOM';

-- 工程参数库
CREATE TABLE engineering_parameter (
    id INT AUTO_INCREMENT PRIMARY KEY,
    param_code VARCHAR(32) NOT NULL UNIQUE COMMENT '参数编码',
    param_name VARCHAR(128) NOT NULL COMMENT '参数名称',
    param_value VARCHAR(256) COMMENT '参数值',
    mat_no VARCHAR(32) COMMENT '关联物料',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) COMMENT='工程参数库';


-- ==================== 模块5: 生产控制系统 ====================

DROP TABLE IF EXISTS make_check;
DROP TABLE IF EXISTS flow_limits;
DROP TABLE IF EXISTS dosing;
DROP TABLE IF EXISTS online;
DROP TABLE IF EXISTS job_card;

-- 作业工单
CREATE TABLE job_card (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '作业单号',
    doc_status VARCHAR(16) DEFAULT '0' COMMENT '状态',
    product_no VARCHAR(32) COMMENT '产品编号',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    process_no VARCHAR(32) COMMENT '工序编号',
    plan_qty DECIMAL(18,4) COMMENT '计划数量',
    actual_qty DECIMAL(18,4) COMMENT '实际数量',
    start_date DATE COMMENT '开始日期',
    end_date DATE COMMENT '结束日期',
    FOREIGN KEY (product_no) REFERENCES product_model_manage(product_no),
    INDEX idx_jc_status (doc_status),
    INDEX idx_jc_product (product_no)
) COMMENT='作业工单';

-- 在制品
CREATE TABLE online (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) COMMENT '关联工单号',
    product_no VARCHAR(32) COMMENT '产品编号',
    process_no VARCHAR(32) COMMENT '工序编号',
    online_qty DECIMAL(18,4) COMMENT '在线数量',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    INDEX idx_ol_product (product_no)
) COMMENT='在线在制品';

-- 配料部件单
CREATE TABLE dosing (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '配料单号',
    product_no VARCHAR(32) COMMENT '产品编号',
    process_no VARCHAR(32) COMMENT '工序编号',
    mat_no VARCHAR(32) COMMENT '物料编码',
    dos_qty DECIMAL(18,4) COMMENT '配料数量',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    INDEX idx_dosing_doc (doc_code)
) COMMENT='配料部件单';

-- 流转权限
CREATE TABLE flow_limits (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_no VARCHAR(32) COMMENT '产品编号',
    from_process VARCHAR(32) COMMENT '来源工序',
    to_process VARCHAR(32) COMMENT '目标工序',
    allowed TINYINT(1) DEFAULT 0 COMMENT '是否允许流转',
    INDEX idx_fl_product (product_no)
) COMMENT='产品流转权限';

-- 在制品盘点
CREATE TABLE make_check (
    id INT AUTO_INCREMENT PRIMARY KEY,
    check_date DATE COMMENT '盘点日期',
    product_no VARCHAR(32) COMMENT '产品编号',
    process_no VARCHAR(32) COMMENT '工序编号',
    book_qty DECIMAL(18,4) COMMENT '账面数量',
    actual_qty DECIMAL(18,4) COMMENT '实际数量',
    diff_qty DECIMAL(18,4) COMMENT '差异数量',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    INDEX idx_mc_check_date (check_date)
) COMMENT='在制品盘点';


-- ==================== 模块6: 品质控制系统 ====================

DROP TABLE IF EXISTS production_resource;
DROP TABLE IF EXISTS online_audit_flow;
DROP TABLE IF EXISTS product_defect_code_base;
DROP TABLE IF EXISTS reason_analysis;
DROP TABLE IF EXISTS quality_abnormal;

-- 品质异常
CREATE TABLE quality_abnormal (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '异常单号',
    client_no VARCHAR(32) COMMENT '客户编号',
    product_no VARCHAR(32) COMMENT '产品编号',
    abnormal_type VARCHAR(64) COMMENT '异常类型',
    abnormal_desc TEXT COMMENT '异常描述',
    severity VARCHAR(16) COMMENT '严重等级',
    report_date DATE COMMENT '报告日期',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    INDEX idx_qa_doc (doc_code),
    INDEX idx_qa_type (abnormal_type)
) COMMENT='品质异常';

-- 原因分析
CREATE TABLE reason_analysis (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL COMMENT '异常单号',
    root_cause TEXT COMMENT '根本原因',
    corrective_action TEXT COMMENT '纠正措施',
    preventive_action TEXT COMMENT '预防措施',
    analyst VARCHAR(64) COMMENT '分析人',
    FOREIGN KEY (doc_code) REFERENCES quality_abnormal(doc_code),
    INDEX idx_ra_doc (doc_code)
) COMMENT='异常原因分析';

-- 缺陷代码库
CREATE TABLE product_defect_code_base (
    id INT AUTO_INCREMENT PRIMARY KEY,
    defect_code VARCHAR(32) NOT NULL UNIQUE COMMENT '缺陷代码',
    defect_name VARCHAR(128) NOT NULL COMMENT '缺陷名称',
    defect_category VARCHAR(64) COMMENT '缺陷分类',
    defect_level VARCHAR(16) COMMENT '缺陷等级',
    INDEX idx_defect_code (defect_code)
) COMMENT='产品缺陷代码库';

-- 在制品报废审核流
CREATE TABLE online_audit_flow (
    id INT AUTO_INCREMENT PRIMARY KEY,
    doc_code VARCHAR(64) NOT NULL UNIQUE COMMENT '报废单号',
    product_no VARCHAR(32) COMMENT '产品编号',
    process_no VARCHAR(32) COMMENT '工序编号',
    scrap_qty DECIMAL(18,4) COMMENT '报废数量',
    audit_status VARCHAR(16) DEFAULT '0' COMMENT '审核状态',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    INDEX idx_audit_status (audit_status)
) COMMENT='在制品报废审核';

-- 缺陷所属生产资源
CREATE TABLE production_resource (
    id INT AUTO_INCREMENT PRIMARY KEY,
    defect_code VARCHAR(32) COMMENT '缺陷代码',
    resource_type VARCHAR(32) COMMENT '资源类型(设备/人员/工序)',
    resource_no VARCHAR(64) COMMENT '资源编号',
    resource_name VARCHAR(128) COMMENT '资源名称',
    FOREIGN KEY (defect_code) REFERENCES product_defect_code_base(defect_code),
    INDEX idx_pr_defect (defect_code)
) COMMENT='缺陷所属生产资源';


-- ==================== 模块7 & 8: 设备管理 + 设备APP ====================

DROP TABLE IF EXISTS device_app_auth;
DROP TABLE IF EXISTS parts_data;
DROP TABLE IF EXISTS check_criterion;
DROP TABLE IF EXISTS maintain_criterion;
DROP TABLE IF EXISTS equipment_param;
DROP TABLE IF EXISTS equipment_category;

-- 设备类别
CREATE TABLE equipment_category (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_no VARCHAR(32) NOT NULL UNIQUE COMMENT '类别编号',
    category_name VARCHAR(128) NOT NULL COMMENT '类别名称',
    maintain_cycle INT COMMENT '保养周期(天)',
    check_cycle INT COMMENT '校验周期(天)',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) COMMENT='设备类别';

-- 设备参数台账
CREATE TABLE equipment_param (
    id INT AUTO_INCREMENT PRIMARY KEY,
    equip_no VARCHAR(32) NOT NULL UNIQUE COMMENT '设备编号',
    equip_name VARCHAR(128) NOT NULL COMMENT '设备名称',
    equip_type VARCHAR(32) COMMENT '设备类型',
    category_no VARCHAR(32) COMMENT '所属类别',
    factory_no VARCHAR(32) COMMENT '工厂编号',
    equip_state VARCHAR(16) COMMENT '设备状态',
    purchase_date DATE COMMENT '购入日期',
    location VARCHAR(128) COMMENT '位置',
    FOREIGN KEY (category_no) REFERENCES equipment_category(category_no),
    INDEX idx_equip_name (equip_name),
    INDEX idx_equip_state (equip_state)
) COMMENT='设备参数台账';

-- 保养准则
CREATE TABLE maintain_criterion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_no VARCHAR(32) NOT NULL COMMENT '类别编号',
    maintain_item VARCHAR(128) NOT NULL COMMENT '保养项目',
    maintain_cycle INT COMMENT '保养周期(天)',
    maintain_standard TEXT COMMENT '保养标准',
    FOREIGN KEY (category_no) REFERENCES equipment_category(category_no),
    INDEX idx_mc_category (category_no)
) COMMENT='保养准则';

-- 校验准则
CREATE TABLE check_criterion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_no VARCHAR(32) NOT NULL COMMENT '类别编号',
    check_item VARCHAR(128) NOT NULL COMMENT '校验项目',
    check_cycle INT COMMENT '校验周期(天)',
    check_standard TEXT COMMENT '校验标准',
    FOREIGN KEY (category_no) REFERENCES equipment_category(category_no),
    INDEX idx_cc_category (category_no)
) COMMENT='校验准则';

-- 配件资料
CREATE TABLE parts_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    parts_no VARCHAR(32) NOT NULL UNIQUE COMMENT '配件编号',
    parts_name VARCHAR(128) NOT NULL COMMENT '配件名称',
    category_no VARCHAR(32) COMMENT '适用类别',
    stock_qty INT DEFAULT 0 COMMENT '库存数量',
    unit VARCHAR(16) COMMENT '单位',
    FOREIGN KEY (category_no) REFERENCES equipment_category(category_no)
) COMMENT='配件资料';

-- 设备APP授权 (模块8 自定义)
CREATE TABLE device_app_auth (
    id INT AUTO_INCREMENT PRIMARY KEY,
    equip_no VARCHAR(32) NOT NULL COMMENT '设备编号',
    user_id VARCHAR(64) NOT NULL COMMENT '用户ID',
    auth_level VARCHAR(16) COMMENT '授权级别(read/write/admin)',
    auth_date DATE COMMENT '授权日期',
    expire_date DATE COMMENT '过期日期',
    is_active TINYINT(1) DEFAULT 1 COMMENT '是否有效',
    FOREIGN KEY (equip_no) REFERENCES equipment_param(equip_no),
    INDEX idx_daa_equip (equip_no),
    INDEX idx_daa_user (user_id)
) COMMENT='设备APP授权';

-- ==================== 完成 ====================

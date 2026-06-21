-- ============================================================
-- ERP 系统课设级种子数据 — 17 张表 / ~68 条记录
-- 覆盖 8 个模块，确保数据驾驶舱 4 KPI + 4 图表均有真实数据
-- 日期范围：2026-01 ~ 2026-08，当月 = 2026-06
-- 工厂：5 个事业部，职能部门：5 个，员工：5 个
-- ============================================================

USE erp_system;
SET NAMES utf8mb4;

-- ================================================================
-- 清空所有表（外键依赖从叶子到根）
-- ================================================================

DELETE FROM reason_analysis;
DELETE FROM online_audit_flow;
DELETE FROM production_resource;
DELETE FROM quality_abnormal;
DELETE FROM product_defect_code_base;
DELETE FROM online;
DELETE FROM job_card;
DELETE FROM delivery_plan;
DELETE FROM packing;
DELETE FROM shipping_plan_details;
DELETE FROM sale_bill;
DELETE FROM material_receipt;
DELETE FROM purchase_order;
DELETE FROM material_project;
DELETE FROM warehouse;
DELETE FROM product_components;
DELETE FROM engineering_parameters;
DELETE FROM product_model_manage;
DELETE FROM product_type;
DELETE FROM product_group;
DELETE FROM equipment_param;
DELETE FROM maintain_criterion;
DELETE FROM check_criterion;
DELETE FROM parts_data;
DELETE FROM device_app_auth;
DELETE FROM equipment_category;
DELETE FROM supplier;
DELETE FROM customer;
DELETE FROM fd_staff;
DELETE FROM fd_dept;
TRUNCATE TABLE factory;

-- ================================================================
-- 模块1: 数据控制中心
-- ================================================================

-- 5 个工厂/事业部
INSERT INTO factory (factory_no, factory_name, factory_type, addr, company_id) VALUES
('FACTORY_001', 'LCD事业部',                       '制造型', '液晶显示器面板制造',                     'COMPANY_001'),
('FACTORY_002', 'LCM事业部',                       '制造型', '液晶显示模组组装制造',                   'COMPANY_001'),
('FACTORY_003', 'TCM事业部',                       '制造型', '触控模组触摸屏制造',                     'COMPANY_001'),
('FACTORY_004', '自动化设备事业部(惠智设备厂)',    '制造型', '非标自动化设备研发制造',                 'COMPANY_001'),
('FACTORY_005', 'IPM芯片研发中心',                 '研发型', '智能功率模组芯片研发',                   'COMPANY_001');

-- 5 个职能部门
INSERT INTO fd_dept (dept_id, dept_name, dept_type, parent_dept, dept_man) VALUES
('DEPT_001', '行政部/总经办',   '行政', NULL, NULL),
('DEPT_002', '人力资源部',      '人事', NULL, NULL),
('DEPT_003', '财务部',          '财务', NULL, NULL),
('DEPT_004', '市场与销售部',    '销售', NULL, NULL),
('DEPT_005', '采购部',          '采购', NULL, NULL);

-- 5 个员工，分别对应 5 个部门
INSERT INTO fd_staff (staff_no, staff_name, dept_id, position, staff_state) VALUES
('STAFF_001', '张总',   'DEPT_001', '行政总监', '有效'),
('STAFF_002', '李经理', 'DEPT_002', '人事经理', '有效'),
('STAFF_003', '王会计', 'DEPT_003', '财务主管', '有效'),
('STAFF_004', '陈经理', 'DEPT_004', '销售总监', '有效'),
('STAFF_005', '赵经理', 'DEPT_005', '采购经理', '有效');


-- ================================================================
-- 模块2: 货品控制
-- ================================================================

INSERT INTO supplier (supplier_no, supplier_name, supplier_type, contact, phone, email, addr, is_active) VALUES
('SUP_001', '深圳晶圆科技有限公司',   '原材料', '赵经理', '13800138001', 'zhao@wafertech.cn',  '深圳市南山区科技园路8号',  1),
('SUP_002', '广州封装材料有限公司',   '辅料',   '钱主管', '13800138002', 'qian@pkgmaterial.cn', '广州市黄埔区科学大道3号', 1),
('SUP_003', '东莞精密仪器有限公司',   '辅料',   '孙工',   '13800138003', 'sun@dgprecision.cn',  '东莞市长安镇振安路12号',  1);

INSERT INTO material_project (mat_no, mat_name, speci_model, category_no, stock_unit_code, product_price, loss_rate, is_mrp, is_active) VALUES
('MAT_001', '晶圆',       '8英寸-Silicon',       'CAT_MAT_01', '片', 500.0000,  0.0200, 1, 1),
('MAT_002', '封装基板',   'BGA-256-4L',           'CAT_MAT_02', '片', 120.0000,  0.0150, 1, 1),
('MAT_003', '焊线',       'φ25μm 金线',          'CAT_MAT_03', '卷', 800.0000,  0.0300, 1, 1),
('MAT_004', '光刻胶',     'ARF-248-Positive',     'CAT_MAT_04', '瓶', 3500.0000, 0.0500, 1, 1),
('MAT_005', '测试探针',   'CANT-050-W',           'CAT_MAT_05', '支', 200.0000,  0.0100, 0, 1);

INSERT INTO warehouse (warehouse_id, warehouse_name, factory_no, material_storehouse, finished_warehouse, mrp_calculation) VALUES
('WH_001', '材料仓', 'FACTORY_001', 1, 0, 1),
('WH_002', '成品仓', 'FACTORY_001', 0, 1, 0);

INSERT INTO purchase_order (doc_code, doc_status, supplier_no, supplier_name, factory_no, doc_date, po_type, currency, total_tax_amount, remark) VALUES
('PO_2026001', '600', 'SUP_001', '深圳晶圆科技有限公司', 'FACTORY_001', '2026-03-15', '标准采购', 'CNY', 250000.0000, 'Q1 晶圆备货'),
('PO_2026002', '600', 'SUP_002', '广州封装材料有限公司', 'FACTORY_001', '2026-04-20', '标准采购', 'CNY', 180000.0000, '基板批量采购'),
('PO_2026003', '0',   'SUP_003', '东莞精密仪器有限公司', 'FACTORY_001', '2026-06-05', '标准采购', 'CNY',  95000.0000, '探针紧急补货');


-- ================================================================
-- 模块3: 销售控制
-- ================================================================

INSERT INTO customer (client_no, cust_name, cust_type, contact, phone, email, currency, is_active) VALUES
('CUST_001', '华为技术有限公司',       '终端客户', '周采购', '13800138010', 'zhou@huawei.com',    'CNY', 1),
('CUST_002', '中兴通讯股份有限公司',   '终端客户', '吴经理', '13800138011', 'wu@zte.com.cn',       'CNY', 1),
('CUST_003', '比亚迪半导体有限公司',   '渠道客户', '郑主管', '13800138012', 'zheng@byd.com',       'CNY', 1);

-- 5 张销售订单：本月(2026-06) 2 张 + 上月(2026-05) 3 张
INSERT INTO sale_bill (doc_code, doc_status, client_no, cust_name, factory_no, currency, total_tax_amount, doc_date, remark) VALUES
('SB_2026001', '600', 'CUST_001', '华为技术有限公司',       'FACTORY_001', 'CNY', 520000.0000, '2026-05-08', 'MCU控制芯片批量订单'),
('SB_2026002', '600', 'CUST_002', '中兴通讯股份有限公司',   'FACTORY_001', 'CNY', 380000.0000, '2026-05-15', '电源管理芯片二期'),
('SB_2026003', '0',   'CUST_002', '中兴通讯股份有限公司',   'FACTORY_001', 'CNY', 410000.0000, '2026-05-25', '电源管理芯片追加订单'),
('SB_2026004', '0',   'CUST_001', '华为技术有限公司',       'FACTORY_001', 'CNY', 485000.0000, '2026-06-03', 'RF前端模块首批'),
('SB_2026005', '0',   'CUST_003', '比亚迪半导体有限公司',   'FACTORY_001', 'CNY', 320000.0000, '2026-06-10', 'MCU样品试产订单');

-- 3 个出货计划，其中 1 个欠交（doc_status != 600）
INSERT INTO delivery_plan (doc_code, doc_status, client_no, factory_no, logistics_com, box_num, planned_date) VALUES
('DP_2026001', '600', 'CUST_001', 'FACTORY_001', '顺丰速运', 12, '2026-05-15'),
('DP_2026002', '600', 'CUST_002', 'FACTORY_001', '德邦物流',  8, '2026-06-05'),
('DP_2026003', '0',   'CUST_001', 'FACTORY_001', '顺丰速运',  5, '2026-06-10');


-- ================================================================
-- 模块4: 智能工程
-- ================================================================

INSERT INTO product_group (group_no, group_name) VALUES
('GROUP_001', 'MCU系列'),
('GROUP_002', '电源管理系列');

INSERT INTO product_type (type_no, type_name, parent_type) VALUES
('TYPE_001', '集成电路', NULL),
('TYPE_002', '射频模块',  NULL);

INSERT INTO product_model_manage (product_no, product_name, client_no, our_factory_no, version, product_type_no, product_group_no, is_active) VALUES
('PROD_001', 'MCU控制芯片 STM32F407',  'CUST_001', 'FACTORY_001', 'V2.1', 'TYPE_001', 'GROUP_001', 1),
('PROD_002', '电源管理芯片 PM8908',    'CUST_002', 'FACTORY_001', 'V1.5', 'TYPE_001', 'GROUP_002', 1),
('PROD_003', '射频前端模块 RF360',     'CUST_003', 'FACTORY_001', 'V3.0', 'TYPE_002', NULL,        1);


-- ================================================================
-- 模块5: 生产控制
-- ================================================================

-- 5 张工单，分布在 2026-01~05，plan_qty 100~500
INSERT INTO job_card (doc_code, doc_status, product_no, factory_no, process_no, plan_qty, actual_qty, start_date, end_date) VALUES
('JC_2026001', '600', 'PROD_001', 'FACTORY_001', 'PROC_001', 300, 295, '2026-01-10', '2026-01-25'),
('JC_2026002', '600', 'PROD_002', 'FACTORY_001', 'PROC_002', 200, 198, '2026-02-15', '2026-02-28'),
('JC_2026003', '600', 'PROD_003', 'FACTORY_001', 'PROC_003', 500, 485, '2026-03-01', '2026-03-20'),
('JC_2026004', '600', 'PROD_001', 'FACTORY_001', 'PROC_001', 400, 388, '2026-04-15', '2026-05-05'),
('JC_2026005', '0',   'PROD_002', 'FACTORY_001', 'PROC_002', 350,   0, '2026-05-20', '2026-06-10');

-- 3 条在制品记录
INSERT INTO online (doc_code, product_no, process_no, online_qty, factory_no) VALUES
('JC_2026004', 'PROD_001', 'PROC_001',  80, 'FACTORY_001'),
('JC_2026005', 'PROD_002', 'PROC_002', 120, 'FACTORY_001'),
('JC_2026003', 'PROD_003', 'PROC_003',  50, 'FACTORY_001');


-- ================================================================
-- 模块6: 品质控制
-- ================================================================

-- 5 条品质异常，类型含"焊接不良""尺寸超差""外观划伤"
INSERT INTO quality_abnormal (doc_code, client_no, product_no, abnormal_type, abnormal_desc, severity, report_date, factory_no) VALUES
('QA_2026001', 'CUST_001', 'PROD_001', '焊接不良', 'QFN封装引脚虚焊，导致信号传输不稳定',            '严重', '2026-03-10', 'FACTORY_001'),
('QA_2026002', 'CUST_002', 'PROD_002', '尺寸超差', 'BGA焊球直径超出公差上限 0.05mm',                '一般', '2026-03-18', 'FACTORY_001'),
('QA_2026003', 'CUST_001', 'PROD_001', '外观划伤', '芯片封装表面存在明显划痕，影响外观良率',         '轻微', '2026-04-05', 'FACTORY_001'),
('QA_2026004', 'CUST_003', 'PROD_003', '焊接不良', '模块接地焊盘冷焊，接触电阻偏高',                 '严重', '2026-05-12', 'FACTORY_001'),
('QA_2026005', 'CUST_002', 'PROD_002', '外观划伤', '封装表面划伤，怀疑运输过程碰撞导致',             '一般', '2026-06-02', 'FACTORY_001');

-- 缺陷代码库：5 条
INSERT INTO product_defect_code_base (defect_code, defect_name, defect_category, defect_level) VALUES
('DEF_001', '焊接不良',  '工艺缺陷', 'A'),
('DEF_002', '尺寸超差',  '尺寸缺陷', 'B'),
('DEF_003', '外观划伤',  '外观缺陷', 'C'),
('DEF_004', '电镀不良',  '工艺缺陷', 'A'),
('DEF_005', '装配松动',  '装配缺陷', 'B');

-- 缺陷所属生产资源（工序维度，关联到 online_audit_flow 的 process_no）
INSERT INTO production_resource (defect_code, resource_type, resource_no, resource_name) VALUES
('DEF_001', '工序', 'PROC_001', 'SMT贴片'),
('DEF_002', '工序', 'PROC_002', 'BGA植球焊接'),
('DEF_003', '工序', 'PROC_003', '模块终检测试'),
('DEF_004', '工序', 'PROC_001', '电镀'),
('DEF_005', '工序', 'PROC_002', '装配');

-- 3 条在制品报废审核，关联对应工序
INSERT INTO online_audit_flow (doc_code, product_no, process_no, scrap_qty, audit_status, factory_no) VALUES
('OAF_2026001', 'PROD_001', 'PROC_001', 15, '1', 'FACTORY_001'),
('OAF_2026002', 'PROD_002', 'PROC_002',  8, '1', 'FACTORY_001'),
('OAF_2026003', 'PROD_003', 'PROC_003', 22, '0', 'FACTORY_001');

-- 原因分析，关联异常单
INSERT INTO reason_analysis (doc_code, root_cause, corrective_action, preventive_action, analyst) VALUES
('QA_2026001', '回流焊温度曲线异常，峰值温度偏低导致焊料未充分熔化',        '调整回流焊温区参数，将峰值温度提高 8℃',    '增加每班次温度曲线监控点',                   '李丽华'),
('QA_2026002', 'BGA植球模具长期使用磨损，球径一致性下降',                  '更换全新植球模具并校准',                    '建立模具使用寿命台账，满 10 万次强制更换',   '李丽华'),
('QA_2026004', '接地焊盘来料表面氧化，焊接浸润性不足',                     '退回供应商更换批次，加强来料检验',          '改善原材料存储环境湿度控制，RH<30%',          '李丽华');


-- ================================================================
-- 模块7 & 8: 设备管理
-- ================================================================

INSERT INTO equipment_category (category_no, category_name, maintain_cycle, check_cycle) VALUES
('CAT_001', '贴片设备', 30,  90),
('CAT_002', '焊接设备', 15,  60),
('CAT_003', '检测设备', 45, 120);

-- 5 台设备，2 台故障，故障设备购入日期在 3 月 & 8 月
INSERT INTO equipment_param (equip_no, equip_name, equip_type, category_no, factory_no, equip_state, purchase_date, location) VALUES
('EQP_001', '高速贴片机 SM482',     '贴片机',    'CAT_001', 'FACTORY_001', '正常', '2025-06-15', 'SMT车间-A区'),
('EQP_002', '回流焊炉 BTU150',      '焊接设备',  'CAT_002', 'FACTORY_001', '故障', '2026-03-10', '焊接车间-B区'),
('EQP_003', '自动光学检测 AOI-800', '检测设备',  'CAT_003', 'FACTORY_001', '正常', '2025-09-20', '检测车间-C区'),
('EQP_004', '金丝球焊机 IHAWK-XL',   '焊接设备',  'CAT_002', 'FACTORY_001', '正常', '2025-11-05', '焊接车间-B区'),
('EQP_005', 'X-Ray 检测仪 X-9500',   '检测设备',  'CAT_003', 'FACTORY_001', '故障', '2026-08-15', '检测车间-C区');

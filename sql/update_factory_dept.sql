-- 清空并重新插入工厂和部门数据
-- 在 MySQL Workbench 中选中 erp_system 数据库后直接执行本文件即可

SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE factory;
TRUNCATE TABLE fd_dept;
TRUNCATE TABLE fd_staff;
SET FOREIGN_KEY_CHECKS = 1;

INSERT INTO factory (factory_no, factory_name, factory_type, addr, company_id) VALUES
('FACTORY_001', 'LCD事业部',                       '制造型', '液晶显示器面板制造',                     'COMPANY_001'),
('FACTORY_002', 'LCM事业部',                       '制造型', '液晶显示模组组装制造',                   'COMPANY_001'),
('FACTORY_003', 'TCM事业部',                       '制造型', '触控模组触摸屏制造',                     'COMPANY_001'),
('FACTORY_004', '自动化设备事业部(惠智设备厂)',    '制造型', '非标自动化设备研发制造',                 'COMPANY_001'),
('FACTORY_005', 'IPM芯片研发中心',                 '研发型', '智能功率模组芯片研发',                   'COMPANY_001');

INSERT INTO fd_dept (dept_id, dept_name, dept_type, parent_dept, dept_man) VALUES
('DEPT_001', '行政部/总经办',   '行政', NULL, NULL),
('DEPT_002', '人力资源部',      '人事', NULL, NULL),
('DEPT_003', '财务部',          '财务', NULL, NULL),
('DEPT_004', '市场与销售部',    '销售', NULL, NULL),
('DEPT_005', '采购部',          '采购', NULL, NULL);

INSERT INTO fd_staff (staff_no, staff_name, dept_id, position, staff_state) VALUES
('STAFF_001', '张总',   'DEPT_001', '行政总监', '有效'),
('STAFF_002', '李经理', 'DEPT_002', '人事经理', '有效'),
('STAFF_003', '王会计', 'DEPT_003', '财务主管', '有效'),
('STAFF_004', '陈经理', 'DEPT_004', '销售总监', '有效'),
('STAFF_005', '赵经理', 'DEPT_005', '采购经理', '有效');

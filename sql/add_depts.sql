-- 新增 6 个业务部门
-- 在 MySQL Workbench 中执行，选中 erp_system 数据库

INSERT INTO fd_dept (dept_id, dept_name, dept_type, parent_dept, dept_man) VALUES
('DEPT_006', '研发部',           '研发', NULL, NULL),
('DEPT_007', '品质管理部(QA/QC)', '品质', NULL, NULL),
('DEPT_008', '生产部/制造部',    '生产', NULL, NULL),
('DEPT_009', '工程部',           '工程', NULL, NULL),
('DEPT_010', '厂务部',           '厂务', NULL, NULL),
('DEPT_011', 'IT信息部',         'IT',   NULL, NULL);

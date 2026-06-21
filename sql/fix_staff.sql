-- 给 fd_staff 表添加 phone 和 email 字段
ALTER TABLE fd_staff ADD COLUMN phone VARCHAR(30) NULL COMMENT '电话' AFTER staff_state;
ALTER TABLE fd_staff ADD COLUMN email VARCHAR(100) NULL COMMENT '邮箱' AFTER phone;

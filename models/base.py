"""
模块1 — 数据控制中心 数据模型
factory / fd_dept / fd_staff / approve_code / approver
"""
from models import db


class Factory(db.Model):
    """工厂 —— 存储工厂基础信息，作为多工厂数据隔离的核心维度"""
    __tablename__ = 'factory'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    factory_no = db.Column(db.String(30), unique=True, nullable=False, comment='工厂编号')
    factory_name = db.Column(db.String(100), nullable=False, comment='工厂名称')
    factory_type = db.Column(db.String(30), comment='工厂类型')
    addr = db.Column(db.String(200), comment='地址')
    company_id = db.Column(db.String(32), comment='所属公司编号')


class Department(db.Model):
    """部门 —— 组织架构树，parent_dept 自引用"""
    __tablename__ = 'fd_dept'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    dept_id = db.Column(db.String(30), unique=True, nullable=False, comment='部门编号')
    dept_name = db.Column(db.String(100), nullable=False, comment='部门名称')
    dept_type = db.Column(db.String(30), comment='部门类型')
    parent_dept = db.Column(db.String(30), db.ForeignKey('fd_dept.dept_id'), comment='上级部门编号(自引用外键)')
    dept_man = db.Column(db.String(50), comment='部门主管')


class Staff(db.Model):
    """员工 —— dept_id 外键关联部门，staff_state 标识在职/离职"""
    __tablename__ = 'fd_staff'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    staff_no = db.Column(db.String(30), unique=True, nullable=False, comment='员工编号')
    staff_name = db.Column(db.String(50), nullable=False, comment='员工姓名')
    dept_id = db.Column(db.String(30), db.ForeignKey('fd_dept.dept_id'), comment='所属部门(外键)')
    position = db.Column(db.String(50), comment='职位')
    staff_state = db.Column(db.String(10), default='1', comment='有效状态: 1=在职, 0=离职')
    phone = db.Column(db.String(30), comment='电话')
    email = db.Column(db.String(100), comment='邮箱')


class ApproveCode(db.Model):
    """审批代码 —— 定义审批流程类型"""
    __tablename__ = 'approve_code'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    approve_code_no = db.Column(db.String(30), unique=True, nullable=False, comment='审批代码编号')
    approve_name = db.Column(db.String(100), nullable=False, comment='审批名称')
    approve_type = db.Column(db.String(30), comment='审批分类')


class Approver(db.Model):
    """审批人员 —— approve_order 决定审批顺序，外键关联审批代码"""
    __tablename__ = 'approver'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    approve_code_no = db.Column(db.String(30), db.ForeignKey('approve_code.approve_code_no'), nullable=False, comment='审批代码(外键)')
    approver_no = db.Column(db.String(30), nullable=False, comment='审批人编号')
    approver_name = db.Column(db.String(50), comment='审批人姓名')
    approve_order = db.Column(db.Integer, comment='审批顺序(1-N)')

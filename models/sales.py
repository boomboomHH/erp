"""
模块3 — 销售控制系统 数据模型
sale_bill / customer / delivery_plan / packing / shipping_plan_details
"""
from models import db
from datetime import datetime


class SaleBill(db.Model):
    """销售订单 —— docstatus 流程: 0未提交→1待审核→600已完成"""
    __tablename__ = 'sale_bill'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='销售单号')
    doc_status = db.Column(db.String(5), default='0', comment='单据状态')
    client_no = db.Column(db.String(30), db.ForeignKey('customer.client_no'), comment='客户编号(外键)')
    cust_name = db.Column(db.String(100), comment='客户名称')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    currency = db.Column(db.String(10), default='CNY', comment='币别')
    total_tax_amount = db.Column(db.Numeric(18, 2), comment='含税金额合计')
    doc_date = db.Column(db.DateTime, default=datetime.utcnow, comment='订单日期')
    remark = db.Column(db.Text, comment='备注')


class Customer(db.Model):
    """客户档案 —— 销售模块基础主数据"""
    __tablename__ = 'customer'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    client_no = db.Column(db.String(30), unique=True, nullable=False, comment='客户编号')
    cust_name = db.Column(db.String(100), nullable=False, comment='客户名称')
    cust_type = db.Column(db.String(30), comment='客户类型')
    contact = db.Column(db.String(50), comment='联系人')
    phone = db.Column(db.String(30), comment='电话')
    email = db.Column(db.String(100), comment='邮箱')
    currency = db.Column(db.String(10), default='CNY', comment='结算币别')
    is_active = db.Column(db.Boolean, default=True, comment='是否启用')


class DeliveryPlan(db.Model):
    """出货计划 —— 销售订单的物流交付安排"""
    __tablename__ = 'delivery_plan'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='计划单号')
    doc_status = db.Column(db.String(5), default='0', comment='状态: 0→600已完成')
    client_no = db.Column(db.String(30), db.ForeignKey('customer.client_no'), comment='客户(外键)')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    logistics_com = db.Column(db.String(100), comment='快递/物流公司')
    box_num = db.Column(db.Integer, comment='箱数')
    planned_date = db.Column(db.DateTime, comment='计划出货日期')


class Packing(db.Model):
    """装箱单 —— 出口业务包装明细，含提单/报关单号"""
    __tablename__ = 'packing'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='装箱单号')
    client_no = db.Column(db.String(30), db.ForeignKey('customer.client_no'), comment='客户(外键)')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    total_tax_amount = db.Column(db.Numeric(18, 2), comment='含税金额合计')
    bill_of_lading_no = db.Column(db.String(100), comment='提单号')
    customs_declaration_no = db.Column(db.String(100), comment='报关单号')


class ShippingPlanDetails(db.Model):
    """出货计划明细 —— 出货计划的行项目，含客户订单号和指派数量"""
    __tablename__ = 'shipping_plan_details'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), db.ForeignKey('delivery_plan.doc_code'), comment='计划单号(外键)')
    our_factory_no = db.Column(db.String(30), comment='本厂编号')
    customer_order = db.Column(db.String(50), comment='客户订单号')
    plan_num = db.Column(db.Numeric(18, 4), comment='计划数量')
    assigned_quantity = db.Column(db.Numeric(18, 4), comment='已指派数量')
    order_type = db.Column(db.String(30), comment='订单类型')

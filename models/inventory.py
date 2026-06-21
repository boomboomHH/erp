"""
模块2 — 货品控制系统 数据模型
supplier / material_project / purchase_order / warehouse / material_receipt
"""
from models import db
from datetime import datetime


class Supplier(db.Model):
    """供应商 —— 存储供应商基础档案"""
    __tablename__ = 'supplier'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    supplier_no = db.Column(db.String(30), unique=True, nullable=False, comment='供应商编号')
    supplier_name = db.Column(db.String(100), nullable=False, comment='供应商名称')
    supplier_type = db.Column(db.String(30), comment='供应商类型')
    contact = db.Column(db.String(50), comment='联系人')
    phone = db.Column(db.String(30), comment='电话')
    email = db.Column(db.String(100), comment='邮箱')
    addr = db.Column(db.String(200), comment='地址')
    is_active = db.Column(db.Boolean, default=True, comment='是否启用')


class MaterialProject(db.Model):
    """物料项目 —— 物料主数据，is_mrp 决定是否参与MRP运算"""
    __tablename__ = 'material_project'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    mat_no = db.Column(db.String(50), unique=True, nullable=False, comment='物料编码')
    mat_name = db.Column(db.String(100), nullable=False, comment='物料名称')
    speci_model = db.Column(db.String(100), comment='规格型号')
    category_no = db.Column(db.String(30), comment='类别编号')
    stock_unit_code = db.Column(db.String(10), comment='库存单位')
    product_price = db.Column(db.Numeric(18, 4), comment='计划价格')
    loss_rate = db.Column(db.Numeric(10, 4), comment='损耗率(%)')
    is_mrp = db.Column(db.Boolean, default=True, comment='是否纳入MRP计算')
    is_active = db.Column(db.Boolean, default=True, comment='是否启用')


class PurchaseOrder(db.Model):
    """采购订单 —— docstatus 0=未提交→1=待审核→600=已完成"""
    __tablename__ = 'purchase_order'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='采购单号')
    doc_status = db.Column(db.String(5), default='0', comment='单据状态: 0=未提交, 1=待审核, 600=已完成')
    supplier_no = db.Column(db.String(30), db.ForeignKey('supplier.supplier_no'), comment='供应商(外键)')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    doc_date = db.Column(db.DateTime, default=datetime.utcnow, comment='单据日期')
    po_type = db.Column(db.String(30), comment='采购类型')
    total_tax_amount = db.Column(db.Numeric(18, 2), comment='含税金额合计')
    remark = db.Column(db.Text, comment='备注')


class Warehouse(db.Model):
    """仓库 —— 标识材料仓/成品仓，决定是否参与MRP运算"""
    __tablename__ = 'warehouse'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    warehouse_id = db.Column(db.String(30), unique=True, nullable=False, comment='仓库编号')
    warehouse_name = db.Column(db.String(100), nullable=False, comment='仓库名称')
    factory_no = db.Column(db.String(30), comment='所属工厂')
    material_storehouse = db.Column(db.Boolean, default=False, comment='材料仓标识')
    finished_warehouse = db.Column(db.Boolean, default=False, comment='成品仓标识')
    mrp_calculation = db.Column(db.Boolean, default=True, comment='是否纳入MRP计算')


class MaterialReceipt(db.Model):
    """材料收货单 —— 关联采购单的入库单据"""
    __tablename__ = 'material_receipt'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='收货单号')
    supplier_no = db.Column(db.String(30), db.ForeignKey('supplier.supplier_no'), comment='供应商(外键)')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    doc_status = db.Column(db.String(5), default='0', comment='单据状态')
    quantity_aggregated = db.Column(db.Numeric(18, 4), comment='数量合计')
    total_tax_amount = db.Column(db.Numeric(18, 2), comment='含税金额合计')
    doc_date = db.Column(db.DateTime, default=datetime.utcnow, comment='收货日期')

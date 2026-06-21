"""
模块7 & 8 — 设备管理 + 设备APP管理 数据模型
equipment_param / equipment_category / maintain_criterion / check_criterion / parts_data / device_app_auth
"""
from models import db
from datetime import datetime


class EquipmentParam(db.Model):
    """设备参数 —— 设备台账主数据"""
    __tablename__ = 'equipment_param'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equip_no = db.Column(db.String(50), unique=True, nullable=False, comment='设备编号')
    equip_name = db.Column(db.String(100), nullable=False, comment='设备名称')
    equip_type = db.Column(db.String(50), comment='设备类型')
    category_no = db.Column(db.String(30), db.ForeignKey('equipment_category.category_no'), comment='设备类别(外键)')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    equip_state = db.Column(db.String(20), default='正常', comment='设备状态: 正常/维修/报废')
    purchase_date = db.Column(db.DateTime, comment='购置日期')
    location = db.Column(db.String(100), comment='安装位置')


class EquipmentCategory(db.Model):
    """设备类别维护 —— 设备的分类体系"""
    __tablename__ = 'equipment_category'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    category_no = db.Column(db.String(30), unique=True, nullable=False, comment='类别编号')
    category_name = db.Column(db.String(100), nullable=False, comment='类别名称')
    maintain_cycle = db.Column(db.Integer, comment='保养周期(天)')
    check_cycle = db.Column(db.Integer, comment='校验周期(天)')


class MaintainCriterion(db.Model):
    """类别保养准则 —— 每个设备类别的保养项目标准"""
    __tablename__ = 'maintain_criterion'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    category_no = db.Column(db.String(30), db.ForeignKey('equipment_category.category_no'), comment='设备类别(外键)')
    maintain_item = db.Column(db.String(100), comment='保养项目')
    maintain_cycle = db.Column(db.Integer, comment='保养周期(天)')
    maintain_standard = db.Column(db.Text, comment='保养标准描述')


class CheckCriterion(db.Model):
    """类别校验准则 —— 每个设备类别的校验项目标准"""
    __tablename__ = 'check_criterion'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    category_no = db.Column(db.String(30), db.ForeignKey('equipment_category.category_no'), comment='设备类别(外键)')
    check_item = db.Column(db.String(100), comment='校验项目')
    check_cycle = db.Column(db.Integer, comment='校验周期(天)')
    check_standard = db.Column(db.Text, comment='校验标准描述')


class PartsData(db.Model):
    """类别配件资料 —— 设备类别的备品备件清单"""
    __tablename__ = 'parts_data'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    parts_no = db.Column(db.String(50), unique=True, nullable=False, comment='配件编号')
    parts_name = db.Column(db.String(100), comment='配件名称')
    category_no = db.Column(db.String(30), db.ForeignKey('equipment_category.category_no'), comment='适用设备类别(外键)')
    stock_qty = db.Column(db.Integer, default=0, comment='库存数量')
    unit = db.Column(db.String(10), comment='单位')


class DeviceAppAuth(db.Model):
    """设备APP授权 —— 移动端设备访问授权记录 (课设自定义表)"""
    __tablename__ = 'device_app_auth'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equip_no = db.Column(db.String(50), db.ForeignKey('equipment_param.equip_no'), comment='设备编号(外键)')
    user_id = db.Column(db.String(50), comment='授权用户ID')
    auth_level = db.Column(db.String(20), default='read', comment='授权级别: read/write/admin')
    auth_date = db.Column(db.DateTime, default=datetime.utcnow, comment='授权日期')
    expire_date = db.Column(db.DateTime, comment='授权过期日')
    is_active = db.Column(db.Boolean, default=True, comment='是否有效')

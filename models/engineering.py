"""
模块4 — 智能工程系统 数据模型
product_model_manage / product_components / engineering_parameters / product_type / product_group
"""
from models import db


class ProductModel(db.Model):
    """产品型号管理 —— 产品主数据，含客户型号和本厂型号映射"""
    __tablename__ = 'product_model_manage'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    product_no = db.Column(db.String(50), unique=True, nullable=False, comment='产品编号')
    product_name = db.Column(db.String(100), nullable=False, comment='产品名称')
    client_no = db.Column(db.String(30), comment='客户编号')
    our_factory_no = db.Column(db.String(30), comment='本厂编号')
    version = db.Column(db.String(20), comment='版本号')
    product_type_no = db.Column(db.String(30), comment='产品类型编号')
    product_group_no = db.Column(db.String(30), comment='产品分组编号')
    is_active = db.Column(db.Boolean, default=True, comment='是否启用')


class ProductComponent(db.Model):
    """产品部件/BOM —— 产品与工序的关联清单"""
    __tablename__ = 'product_components'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    plugin_no = db.Column(db.String(50), unique=True, nullable=False, comment='部件编号')
    product_description = db.Column(db.String(200), comment='部件描述')
    client_no = db.Column(db.String(30), comment='客户编号')
    our_factory_no = db.Column(db.String(30), comment='本厂编号')
    customer_model = db.Column(db.String(100), comment='客户型号')
    product_no = db.Column(db.String(50), db.ForeignKey('product_model_manage.product_no'), comment='所属产品(外键)')
    relation_procedure = db.Column(db.String(100), comment='关联工序')


class EngineeringParameter(db.Model):
    """工程参数库 —— 物料的工艺参数配置"""
    __tablename__ = 'engineering_parameters'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    param_code = db.Column(db.String(50), unique=True, nullable=False, comment='参数编码')
    param_name = db.Column(db.String(100), comment='参数名称')
    param_value = db.Column(db.String(200), comment='参数值')
    mat_no = db.Column(db.String(50), comment='关联物料编码')
    factory_no = db.Column(db.String(30), comment='工厂编号')


class ProductType(db.Model):
    """产品类型 —— 产品分类体系"""
    __tablename__ = 'product_type'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    type_no = db.Column(db.String(30), unique=True, nullable=False, comment='类型编号')
    type_name = db.Column(db.String(100), nullable=False, comment='类型名称')
    parent_type = db.Column(db.String(30), comment='上级类型')


class ProductGroup(db.Model):
    """产品分组 —— 产品分组管理"""
    __tablename__ = 'product_group'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    group_no = db.Column(db.String(30), unique=True, nullable=False, comment='分组编号')
    group_name = db.Column(db.String(100), nullable=False, comment='分组名称')

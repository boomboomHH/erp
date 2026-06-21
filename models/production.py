"""
模块5 — 生产控制系统 数据模型
job_card / online / dosing / flow_limits / make_check
"""
from models import db
from datetime import datetime


class JobCard(db.Model):
    """作业单/工单 —— 生产任务核心单据，按产品和工序下达"""
    __tablename__ = 'job_card'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='作业单号')
    doc_status = db.Column(db.String(5), default='0', comment='单据状态')
    product_no = db.Column(db.String(50), db.ForeignKey('product_model_manage.product_no'), comment='产品编号(外键)')
    factory_no = db.Column(db.String(30), comment='工厂编号')
    process_no = db.Column(db.String(30), comment='工序编号')
    plan_qty = db.Column(db.Numeric(18, 4), comment='计划数量')
    actual_qty = db.Column(db.Numeric(18, 4), comment='实际完成数量')
    start_date = db.Column(db.DateTime, comment='计划开工日')
    end_date = db.Column(db.DateTime, comment='计划完工日')


class Online(db.Model):
    """在制品 WIP —— 跟踪各工序在线流转的产品状态"""
    __tablename__ = 'online'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), comment='关联作业单号')
    product_no = db.Column(db.String(50), comment='产品编号')
    process_no = db.Column(db.String(30), comment='当前工序')
    online_qty = db.Column(db.Numeric(18, 4), comment='在线数量')
    factory_no = db.Column(db.String(30), comment='工厂编号')


class Dosing(db.Model):
    """配料部件单 —— 工单的物料配料清单"""
    __tablename__ = 'dosing'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='配料单号')
    product_no = db.Column(db.String(50), comment='产品编号')
    process_no = db.Column(db.String(30), comment='工序编号')
    mat_no = db.Column(db.String(50), comment='物料编码')
    dos_qty = db.Column(db.Numeric(18, 4), comment='配料数量')
    factory_no = db.Column(db.String(30), comment='工厂编号')


class FlowLimits(db.Model):
    """产品流转权限 —— 控制产品在各工序之间的流转规则"""
    __tablename__ = 'flow_limits'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    product_no = db.Column(db.String(50), comment='产品编号')
    from_process = db.Column(db.String(30), comment='来源工序')
    to_process = db.Column(db.String(30), comment='目标工序')
    allowed = db.Column(db.Boolean, default=True, comment='是否允许流转')


class MakeCheck(db.Model):
    """在制品盘点 —— 定期盘点在制品数量，记录差异"""
    __tablename__ = 'make_check'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    check_date = db.Column(db.DateTime, default=datetime.utcnow, comment='盘点日期')
    product_no = db.Column(db.String(50), comment='产品编号')
    process_no = db.Column(db.String(30), comment='工序编号')
    book_qty = db.Column(db.Numeric(18, 4), comment='账面数量')
    actual_qty = db.Column(db.Numeric(18, 4), comment='实际数量')
    diff_qty = db.Column(db.Numeric(18, 4), comment='差异数量')
    factory_no = db.Column(db.String(30), comment='工厂编号')

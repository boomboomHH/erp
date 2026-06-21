"""
模块6 — 品质控制系统 数据模型
quality_abnormal / reason_analysis / product_defect_code_base / online_audit_flow / production_resource
"""
from models import db
from datetime import datetime


class QualityAbnormal(db.Model):
    """品质异常/客诉 —— 记录客户投诉和内部异常"""
    __tablename__ = 'quality_abnormal'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='异常单号')
    client_no = db.Column(db.String(30), comment='客户编号')
    product_no = db.Column(db.String(50), comment='产品编号')
    abnormal_type = db.Column(db.String(50), comment='异常类型')
    abnormal_desc = db.Column(db.Text, comment='异常描述')
    report_date = db.Column(db.DateTime, default=datetime.utcnow, comment='报告日期')
    severity = db.Column(db.String(10), comment='严重等级: A/B/C')
    factory_no = db.Column(db.String(30), comment='工厂编号')


class ReasonAnalysis(db.Model):
    """原因分析 —— 异常单的根本原因与纠正措施"""
    __tablename__ = 'reason_analysis'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), db.ForeignKey('quality_abnormal.doc_code'), comment='关联异常单号(外键)')
    root_cause = db.Column(db.Text, comment='根本原因')
    corrective_action = db.Column(db.Text, comment='纠正措施')
    preventive_action = db.Column(db.Text, comment='预防措施')
    analyst = db.Column(db.String(50), comment='分析人')


class ProductDefectCode(db.Model):
    """产品缺陷代码库 —— 标准化缺陷分类，含等级"""
    __tablename__ = 'product_defect_code_base'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    defect_code = db.Column(db.String(50), unique=True, nullable=False, comment='缺陷代码')
    defect_name = db.Column(db.String(100), comment='缺陷名称')
    defect_category = db.Column(db.String(50), comment='缺陷分类')
    defect_level = db.Column(db.String(10), comment='缺陷等级')


class OnlineAuditFlow(db.Model):
    """在制品报废审核流 —— 报废申请→审批流程"""
    __tablename__ = 'online_audit_flow'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doc_code = db.Column(db.String(50), unique=True, nullable=False, comment='报废单号')
    product_no = db.Column(db.String(50), comment='产品编号')
    process_no = db.Column(db.String(30), comment='工序编号')
    scrap_qty = db.Column(db.Numeric(18, 4), comment='报废数量')
    audit_status = db.Column(db.String(5), default='0', comment='审批状态')
    factory_no = db.Column(db.String(30), comment='工厂编号')


class ProductionResource(db.Model):
    """缺陷归属生产资源 —— 缺陷关联的工序/设备/人员"""
    __tablename__ = 'production_resource'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    defect_code = db.Column(db.String(50), db.ForeignKey('product_defect_code_base.defect_code'), comment='缺陷代码(外键)')
    resource_type = db.Column(db.String(30), comment='资源类型: 工序/设备/人员')
    resource_no = db.Column(db.String(50), comment='资源编号')
    resource_name = db.Column(db.String(100), comment='资源名称')

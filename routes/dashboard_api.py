"""
数据驾驶舱 API — 从 MySQL 实时查询 KPI 和图表数据
"""
from flask import Blueprint, jsonify
from sqlalchemy import func, extract
from datetime import datetime
from models import db
from models.sales import SaleBill, DeliveryPlan
from models.production import JobCard
from models.quality import QualityAbnormal, OnlineAuditFlow, ProductDefectCode, ProductionResource
from models.equipment import EquipmentParam

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
def get_dashboard():
    now = datetime.utcnow()
    year = now.year
    month = now.month

    # ---- KPI 1: 新订单数（本月） ----
    new_orders = db.session.query(func.count(SaleBill.id)).filter(
        extract('year', SaleBill.doc_date) == year,
        extract('month', SaleBill.doc_date) == month
    ).scalar() or 0

    # ---- KPI 2: 报废率 ----
    scrap_total = db.session.query(
        func.coalesce(func.sum(OnlineAuditFlow.scrap_qty), 0)
    ).scalar()
    plan_total = db.session.query(
        func.coalesce(func.sum(JobCard.plan_qty), 0)
    ).scalar()
    scrap_total_f = float(scrap_total)
    plan_total_f = float(plan_total)
    scrap_rate = round(scrap_total_f / plan_total_f * 100, 2) if plan_total_f > 0 else 0

    # ---- KPI 3: 欠交订单数 ----
    back_orders = db.session.query(func.count(DeliveryPlan.id)).filter(
        DeliveryPlan.doc_status != '600'
    ).scalar() or 0

    # ---- KPI 4: 设备故障数 ----
    device_faults = db.session.query(func.count(EquipmentParam.id)).filter(
        EquipmentParam.equip_state == '故障'
    ).scalar() or 0

    # ---- 图表1: 年度产出趋势（12个月） ----
    output_trend = []
    for m in range(1, 13):
        qty = db.session.query(
            func.coalesce(func.sum(JobCard.plan_qty), 0)
        ).filter(
            extract('year', JobCard.start_date) == year,
            extract('month', JobCard.start_date) == m
        ).scalar()
        output_trend.append(float(qty) if qty else 0)

    # ---- 图表2: 报废 TOP10 ----
    scrap_top_rows = db.session.query(
        ProductDefectCode.defect_code,
        ProductDefectCode.defect_name,
        func.coalesce(func.sum(OnlineAuditFlow.scrap_qty), 0).label('total')
    ).join(
        ProductionResource,
        ProductionResource.defect_code == ProductDefectCode.defect_code
    ).join(
        OnlineAuditFlow,
        (OnlineAuditFlow.process_no == ProductionResource.resource_no) &
        (ProductionResource.resource_type == '工序')
    ).group_by(
        ProductDefectCode.defect_code,
        ProductDefectCode.defect_name
    ).order_by(
        func.sum(OnlineAuditFlow.scrap_qty).desc()
    ).limit(10).all()

    scrap_top = [
        {'name': row.defect_name or row.defect_code, 'value': float(row.total)}
        for row in scrap_top_rows
    ]

    # ---- 图表3: 投诉类别分布 ----
    complaint_rows = db.session.query(
        QualityAbnormal.abnormal_type,
        func.count(QualityAbnormal.id).label('cnt')
    ).group_by(
        QualityAbnormal.abnormal_type
    ).order_by(
        func.count(QualityAbnormal.id).desc()
    ).all()

    complaint_dist = [
        {'name': row.abnormal_type or '未分类', 'value': row.cnt}
        for row in complaint_rows
    ]

    # ---- 图表4: 设备故障趋势（12个月） ----
    # 注: equipment_param 表无故障时间字段，以 purchase_date 近似按月统计故障设备数
    fault_trend = []
    for m in range(1, 13):
        cnt = db.session.query(func.count(EquipmentParam.id)).filter(
            EquipmentParam.equip_state == '故障',
            extract('year', EquipmentParam.purchase_date) == year,
            extract('month', EquipmentParam.purchase_date) == m
        ).scalar() or 0
        fault_trend.append(cnt)

    return jsonify({
        'kpi': {
            'new_orders': new_orders,
            'scrap_rate': scrap_rate,
            'back_orders': back_orders,
            'device_faults': device_faults
        },
        'charts': {
            'output_trend': output_trend,
            'scrap_top': scrap_top,
            'complaint_dist': complaint_dist,
            'fault_trend': fault_trend
        }
    })

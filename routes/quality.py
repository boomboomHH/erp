"""
模块6 — 品质控制系统 RESTful API
quality_abnormal / reason_analysis / product_defect_code_base / online_audit_flow / production_resource
"""
from flask import Blueprint, request, jsonify
from models import db
from models.quality import QualityAbnormal, ReasonAnalysis, ProductDefectCode, OnlineAuditFlow, ProductionResource

quality_bp = Blueprint('quality', __name__)


def crud(bp, model, prefix, fields, schema_func):
    @bp.route(f'/{prefix}s', methods=['GET'])
    def _list():
        query = model.query
        search = request.args.get('search', '')
        if search:
            filters = [col.ilike(f'%{search}%') for col in model.__table__.columns if isinstance(col.type, db.String)]
            if filters: query = query.filter(db.or_(*filters))
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        return jsonify({'items': [schema_func(i) for i in pagination.items],
                        'total': pagination.total, 'page': page, 'pages': pagination.pages})
    _list.__name__ = f'_list_{prefix}'

    @bp.route(f'/{prefix}s/<int:id>', methods=['GET'])
    def _get(id):
        return jsonify(schema_func(model.query.get_or_404(id)))
    _get.__name__ = f'_get_{prefix}'

    @bp.route(f'/{prefix}s', methods=['POST'])
    def _create():
        data = request.get_json()
        item = model(**{k: data[k] for k in fields if k in data})
        db.session.add(item)
        db.session.commit()
        return jsonify({'message': '创建成功', 'id': item.id}), 201
    _create.__name__ = f'_create_{prefix}'

    @bp.route(f'/{prefix}s/<int:id>', methods=['PUT'])
    def _update(id):
        data = request.get_json()
        item = model.query.get_or_404(id)
        for k in fields:
            if k in data: setattr(item, k, data[k])
        db.session.commit()
        return jsonify({'message': '更新成功'})
    _update.__name__ = f'_update_{prefix}'

    @bp.route(f'/{prefix}s/<int:id>', methods=['DELETE'])
    def _delete(id):
        model.query.get_or_404(id)
        model.query.filter_by(id=id).delete()
        db.session.commit()
        return jsonify({'message': '删除成功'})
    _delete.__name__ = f'_delete_{prefix}'


crud(quality_bp, QualityAbnormal, 'qa',
     ['doc_code','client_no','product_no','abnormal_type','abnormal_desc','severity','factory_no'],
     lambda q: {'id': q.id, 'doc_code': q.doc_code, 'client_no': q.client_no,
                'product_no': q.product_no, 'abnormal_type': q.abnormal_type,
                'abnormal_desc': q.abnormal_desc, 'severity': q.severity,
                'report_date': q.report_date.isoformat() if q.report_date else None,
                'factory_no': q.factory_no})

crud(quality_bp, ReasonAnalysis, 'ra',
     ['doc_code','root_cause','corrective_action','preventive_action','analyst'],
     lambda r: {'id': r.id, 'doc_code': r.doc_code, 'root_cause': r.root_cause,
                'corrective_action': r.corrective_action, 'preventive_action': r.preventive_action,
                'analyst': r.analyst})

crud(quality_bp, ProductDefectCode, 'dc',
     ['defect_code','defect_name','defect_category','defect_level'],
     lambda d: {'id': d.id, 'defect_code': d.defect_code, 'defect_name': d.defect_name,
                'defect_category': d.defect_category, 'defect_level': d.defect_level})

crud(quality_bp, OnlineAuditFlow, 'af',
     ['doc_code','product_no','process_no','scrap_qty','audit_status','factory_no'],
     lambda a: {'id': a.id, 'doc_code': a.doc_code, 'product_no': a.product_no,
                'process_no': a.process_no, 'scrap_qty': str(a.scrap_qty),
                'audit_status': a.audit_status, 'factory_no': a.factory_no})

crud(quality_bp, ProductionResource, 'pr',
     ['defect_code','resource_type','resource_no','resource_name'],
     lambda p: {'id': p.id, 'defect_code': p.defect_code, 'resource_type': p.resource_type,
                'resource_no': p.resource_no, 'resource_name': p.resource_name})

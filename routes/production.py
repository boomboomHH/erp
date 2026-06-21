"""
模块5 — 生产控制系统 RESTful API
job_card / online / dosing / flow_limits / make_check
"""
from flask import Blueprint, request, jsonify
from models import db
from models.production import JobCard, Online, Dosing, FlowLimits, MakeCheck

production_bp = Blueprint('production', __name__)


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


crud(production_bp, JobCard, 'jc',
     ['doc_code','doc_status','product_no','factory_no','process_no','plan_qty','actual_qty','start_date','end_date'],
     lambda j: {'id': j.id, 'doc_code': j.doc_code, 'doc_status': j.doc_status,
                'product_no': j.product_no, 'factory_no': j.factory_no,
                'process_no': j.process_no, 'plan_qty': str(j.plan_qty),
                'actual_qty': str(j.actual_qty),
                'start_date': j.start_date.isoformat() if j.start_date else None,
                'end_date': j.end_date.isoformat() if j.end_date else None})

crud(production_bp, Online, 'ol',
     ['doc_code','product_no','process_no','online_qty','factory_no'],
     lambda o: {'id': o.id, 'doc_code': o.doc_code, 'product_no': o.product_no,
                'process_no': o.process_no, 'online_qty': str(o.online_qty), 'factory_no': o.factory_no})

crud(production_bp, Dosing, 'ds',
     ['doc_code','product_no','process_no','mat_no','dos_qty','factory_no'],
     lambda d: {'id': d.id, 'doc_code': d.doc_code, 'product_no': d.product_no,
                'process_no': d.process_no, 'mat_no': d.mat_no,
                'dos_qty': str(d.dos_qty), 'factory_no': d.factory_no})

crud(production_bp, FlowLimits, 'fl',
     ['product_no','from_process','to_process','allowed'],
     lambda f: {'id': f.id, 'product_no': f.product_no, 'from_process': f.from_process,
                'to_process': f.to_process, 'allowed': f.allowed})

crud(production_bp, MakeCheck, 'mk',
     ['product_no','process_no','book_qty','actual_qty','diff_qty','factory_no'],
     lambda m: {'id': m.id, 'check_date': m.check_date.isoformat() if m.check_date else None,
                'product_no': m.product_no, 'process_no': m.process_no,
                'book_qty': str(m.book_qty), 'actual_qty': str(m.actual_qty),
                'diff_qty': str(m.diff_qty), 'factory_no': m.factory_no})

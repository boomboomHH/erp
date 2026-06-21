"""
模块4 — 智能工程系统 RESTful API
product_model_manage / product_components / engineering_parameters / product_type / product_group
"""
from flask import Blueprint, request, jsonify
from models import db
from models.engineering import ProductModel, ProductComponent, EngineeringParameter, ProductType, ProductGroup

engineering_bp = Blueprint('engineering', __name__)


def crud(bp, model, prefix, fields, schema_func):
    """通用 CRUD"""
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


# ProductModel
crud(engineering_bp, ProductModel, 'pm',
     ['product_no','product_name','client_no','our_factory_no','version','product_type_no','product_group_no','is_active'],
     lambda p: {'id': p.id, 'product_no': p.product_no, 'product_name': p.product_name,
                'client_no': p.client_no, 'our_factory_no': p.our_factory_no,
                'version': p.version, 'product_type_no': p.product_type_no,
                'product_group_no': p.product_group_no, 'is_active': p.is_active})

# ProductComponent (BOM)
crud(engineering_bp, ProductComponent, 'pc',
     ['plugin_no','product_description','client_no','our_factory_no','customer_model','product_no','relation_procedure'],
     lambda c: {'id': c.id, 'plugin_no': c.plugin_no, 'product_description': c.product_description,
                'client_no': c.client_no, 'our_factory_no': c.our_factory_no,
                'customer_model': c.customer_model, 'product_no': c.product_no,
                'relation_procedure': c.relation_procedure})

# EngineeringParameter
crud(engineering_bp, EngineeringParameter, 'ep',
     ['param_code','param_name','param_value','mat_no','factory_no'],
     lambda e: {'id': e.id, 'param_code': e.param_code, 'param_name': e.param_name,
                'param_value': e.param_value, 'mat_no': e.mat_no, 'factory_no': e.factory_no})

# ProductType
crud(engineering_bp, ProductType, 'pt',
     ['type_no','type_name','parent_type'],
     lambda t: {'id': t.id, 'type_no': t.type_no, 'type_name': t.type_name, 'parent_type': t.parent_type})

# ProductGroup
crud(engineering_bp, ProductGroup, 'pg',
     ['group_no','group_name'],
     lambda g: {'id': g.id, 'group_no': g.group_no, 'group_name': g.group_name})

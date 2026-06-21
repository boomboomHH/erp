"""
模块2 — 货品控制系统 RESTful API
supplier / material_project / purchase_order / warehouse / material_receipt
"""
from flask import Blueprint, request, jsonify
from models import db
from models.inventory import Supplier, MaterialProject, PurchaseOrder, Warehouse, MaterialReceipt

inventory_bp = Blueprint('inventory', __name__)


def paginate(query, schema_func):
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    search = request.args.get('search', '')
    if search:
        query = query.filter(db.or_(
            *[c.ilike(f'%{search}%') for c in query.column_descriptions if hasattr(c.get('expr', None) if hasattr(c, 'get') else None, 'ilike')]
        ))
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return {'items': [schema_func(item) for item in pagination.items],
            'total': pagination.total, 'page': page, 'pages': pagination.pages}


def crud_routes(bp, model, prefix, fields, schema_func):
    """通用 CRUD 路由工厂"""
    @bp.route(f'/{prefix}s', methods=['GET'])
    def list_fn():
        query = model.query
        search = request.args.get('search', '')
        if search:
            like_filters = []
            for col in model.__table__.columns:
                if isinstance(col.type, db.String):
                    like_filters.append(col.ilike(f'%{search}%'))
            if like_filters:
                query = query.filter(db.or_(*like_filters))
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        return jsonify({'items': [schema_func(item) for item in pagination.items],
                        'total': pagination.total, 'page': page, 'pages': pagination.pages})

    @bp.route(f'/{prefix}s/<int:id>', methods=['GET'])
    def get_fn(id):
        item = model.query.get_or_404(id)
        return jsonify(schema_func(item))

    @bp.route(f'/{prefix}s', methods=['POST'])
    def create_fn():
        data = request.get_json()
        item = model(**{k: data[k] for k in fields if k in data})
        db.session.add(item)
        db.session.commit()
        return jsonify({'message': '创建成功', 'id': item.id}), 201

    @bp.route(f'/{prefix}s/<int:id>', methods=['PUT'])
    def update_fn(id):
        data = request.get_json()
        item = model.query.get_or_404(id)
        for k in fields:
            if k in data: setattr(item, k, data[k])
        db.session.commit()
        return jsonify({'message': '更新成功'})

    @bp.route(f'/{prefix}s/<int:id>', methods=['DELETE'])
    def delete_fn(id):
        model.query.get_or_404(id)
        model.query.filter_by(id=id).delete()
        db.session.commit()
        return jsonify({'message': '删除成功'})

    # 避免函数名冲突：用闭包延迟注册
    list_fn.__name__ = f'list_{prefix}s'
    get_fn.__name__ = f'get_{prefix}'
    create_fn.__name__ = f'create_{prefix}'
    update_fn.__name__ = f'update_{prefix}'
    delete_fn.__name__ = f'delete_{prefix}'


# Supplier
inventory_fields_supplier = ['supplier_no','supplier_name','supplier_type','contact','phone','email','addr','is_active']
crud_routes(inventory_bp, Supplier, 'supplier', inventory_fields_supplier, lambda s: {
    'id': s.id, 'supplier_no': s.supplier_no, 'supplier_name': s.supplier_name,
    'supplier_type': s.supplier_type, 'contact': s.contact, 'phone': s.phone,
    'email': s.email, 'addr': s.addr, 'is_active': s.is_active
})

# MaterialProject —— 特殊字段名 mat_no
inventory_fields_mat = ['mat_no','mat_name','speci_model','category_no','stock_unit_code','product_price','loss_rate','is_mrp','is_active']
crud_routes(inventory_bp, MaterialProject, 'material', inventory_fields_mat, lambda m: {
    'id': m.id, 'mat_no': m.mat_no, 'mat_name': m.mat_name,
    'speci_model': m.speci_model, 'category_no': m.category_no,
    'stock_unit_code': m.stock_unit_code, 'is_mrp': m.is_mrp, 'is_active': m.is_active
})

# PurchaseOrder
inventory_fields_po = ['doc_code','doc_status','supplier_no','factory_no','po_type','total_tax_amount','remark']
crud_routes(inventory_bp, PurchaseOrder, 'purchase-order', inventory_fields_po, lambda p: {
    'id': p.id, 'doc_code': p.doc_code, 'doc_status': p.doc_status,
    'supplier_no': p.supplier_no, 'factory_no': p.factory_no,
    'po_type': p.po_type, 'total_tax_amount': str(p.total_tax_amount),
    'doc_date': p.doc_date.isoformat() if p.doc_date else None, 'remark': p.remark
})

# Warehouse
inventory_fields_wh = ['warehouse_id','warehouse_name','factory_no','material_storehouse','finished_warehouse','mrp_calculation']
crud_routes(inventory_bp, Warehouse, 'warehouse', inventory_fields_wh, lambda w: {
    'id': w.id, 'warehouse_id': w.warehouse_id, 'warehouse_name': w.warehouse_name,
    'factory_no': w.factory_no, 'material_storehouse': w.material_storehouse,
    'finished_warehouse': w.finished_warehouse, 'mrp_calculation': w.mrp_calculation
})

# MaterialReceipt
inventory_fields_mr = ['doc_code','supplier_no','factory_no','doc_status','quantity_aggregated','total_tax_amount']
crud_routes(inventory_bp, MaterialReceipt, 'material-receipt', inventory_fields_mr, lambda r: {
    'id': r.id, 'doc_code': r.doc_code, 'supplier_no': r.supplier_no,
    'factory_no': r.factory_no, 'doc_status': r.doc_status,
    'doc_date': r.doc_date.isoformat() if r.doc_date else None
})

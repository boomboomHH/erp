"""
模块3 — 销售控制系统 RESTful API
sale_bill / customer / delivery_plan / packing / shipping_plan_details
"""
from flask import Blueprint, request, jsonify
from models import db
from models.sales import Customer, SaleBill, DeliveryPlan, Packing, ShippingPlanDetails

sales_bp = Blueprint('sales', __name__)


def crud(bp, model, prefix, fields, schema_func):
    """通用 CRUD（闭包包装避免函数名冲突）"""
    @bp.route(f'/{prefix}s', methods=['GET'])
    def _list():
        query = model.query
        search = request.args.get('search', '')
        if search:
            filters = []
            for col in model.__table__.columns:
                if isinstance(col.type, db.String):
                    filters.append(col.ilike(f'%{search}%'))
            if filters:
                query = query.filter(db.or_(*filters))
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        return jsonify({'items': [schema_func(item) for item in pagination.items],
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


# Customer
crud(sales_bp, Customer, 'cu',
     ['client_no','cust_name','cust_type','contact','phone','email','currency','is_active'],
     lambda c: {'id': c.id, 'client_no': c.client_no, 'cust_name': c.cust_name,
                'cust_type': c.cust_type, 'contact': c.contact, 'phone': c.phone,
                'email': c.email, 'currency': c.currency, 'is_active': c.is_active})

# SaleBill
crud(sales_bp, SaleBill, 'sb',
     ['doc_code','doc_status','client_no','cust_name','factory_no','currency','total_tax_amount','remark'],
     lambda s: {'id': s.id, 'doc_code': s.doc_code, 'doc_status': s.doc_status,
                'client_no': s.client_no, 'cust_name': s.cust_name,
                'factory_no': s.factory_no, 'currency': s.currency,
                'total_tax_amount': str(s.total_tax_amount),
                'doc_date': s.doc_date.isoformat() if s.doc_date else None,
                'remark': s.remark})

# DeliveryPlan
crud(sales_bp, DeliveryPlan, 'dp',
     ['doc_code','doc_status','client_no','factory_no','logistics_com','box_num','planned_date'],
     lambda d: {'id': d.id, 'doc_code': d.doc_code, 'doc_status': d.doc_status,
                'client_no': d.client_no, 'factory_no': d.factory_no,
                'logistics_com': d.logistics_com, 'box_num': d.box_num,
                'planned_date': d.planned_date.isoformat() if d.planned_date else None})

# Packing
crud(sales_bp, Packing, 'pk',
     ['doc_code','client_no','factory_no','total_tax_amount','bill_of_lading_no','customs_declaration_no'],
     lambda p: {'id': p.id, 'doc_code': p.doc_code, 'client_no': p.client_no,
                'factory_no': p.factory_no, 'total_tax_amount': str(p.total_tax_amount),
                'bill_of_lading_no': p.bill_of_lading_no,
                'customs_declaration_no': p.customs_declaration_no})

# ShippingPlanDetails
crud(sales_bp, ShippingPlanDetails, 'sd',
     ['doc_code','our_factory_no','customer_order','plan_num','assigned_quantity','order_type'],
     lambda s: {'id': s.id, 'doc_code': s.doc_code, 'our_factory_no': s.our_factory_no,
                'customer_order': s.customer_order, 'plan_num': str(s.plan_num),
                'assigned_quantity': str(s.assigned_quantity), 'order_type': s.order_type})

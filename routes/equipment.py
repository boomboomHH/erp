"""
模块7 & 8 — 设备管理 + 设备APP管理 RESTful API
equipment_param / equipment_category / maintain_criterion / check_criterion / parts_data / device_app_auth
"""
from flask import Blueprint, request, jsonify
from models import db
from models.equipment import (
    EquipmentParam, EquipmentCategory, MaintainCriterion,
    CheckCriterion, PartsData, DeviceAppAuth
)

equipment_bp = Blueprint('equipment', __name__)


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


crud(equipment_bp, EquipmentParam, 'eq',
     ['equip_no','equip_name','equip_type','category_no','factory_no','equip_state','purchase_date','location'],
     lambda e: {'id': e.id, 'equip_no': e.equip_no, 'equip_name': e.equip_name,
                'equip_type': e.equip_type, 'category_no': e.category_no,
                'factory_no': e.factory_no, 'equip_state': e.equip_state,
                'purchase_date': e.purchase_date.isoformat() if e.purchase_date else None,
                'location': e.location})

crud(equipment_bp, EquipmentCategory, 'ec',
     ['category_no','category_name','maintain_cycle','check_cycle'],
     lambda c: {'id': c.id, 'category_no': c.category_no, 'category_name': c.category_name,
                'maintain_cycle': c.maintain_cycle, 'check_cycle': c.check_cycle})

crud(equipment_bp, MaintainCriterion, 'mc',
     ['category_no','maintain_item','maintain_cycle','maintain_standard'],
     lambda m: {'id': m.id, 'category_no': m.category_no, 'maintain_item': m.maintain_item,
                'maintain_cycle': m.maintain_cycle, 'maintain_standard': m.maintain_standard})

crud(equipment_bp, CheckCriterion, 'cc',
     ['category_no','check_item','check_cycle','check_standard'],
     lambda c: {'id': c.id, 'category_no': c.category_no, 'check_item': c.check_item,
                'check_cycle': c.check_cycle, 'check_standard': c.check_standard})

crud(equipment_bp, PartsData, 'pa',
     ['parts_no','parts_name','category_no','stock_qty','unit'],
     lambda p: {'id': p.id, 'parts_no': p.parts_no, 'parts_name': p.parts_name,
                'category_no': p.category_no, 'stock_qty': p.stock_qty, 'unit': p.unit})

crud(equipment_bp, DeviceAppAuth, 'da',
     ['equip_no','user_id','auth_level','expire_date','is_active'],
     lambda d: {'id': d.id, 'equip_no': d.equip_no, 'user_id': d.user_id,
                'auth_level': d.auth_level,
                'auth_date': d.auth_date.isoformat() if d.auth_date else None,
                'expire_date': d.expire_date.isoformat() if d.expire_date else None,
                'is_active': d.is_active})

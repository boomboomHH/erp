"""
模块1 — 数据控制中心 RESTful API
factory / department / staff / approve_code / approver
"""
from flask import Blueprint, request, jsonify
from models import db
from models.base import Factory, Department, Staff, ApproveCode, Approver

base_bp = Blueprint('base', __name__)


def paginate(model, query, schema_func, sort_map=None):
    """通用分页+模糊搜索+排序"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    search = request.args.get('search', '')
    sort = request.args.get('sort', '')
    order = request.args.get('order', 'asc')
    if search and hasattr(model, 'name'):
        query = query.filter(model.name.ilike(f'%{search}%'))
    if sort and sort_map and sort in sort_map:
        col = sort_map[sort]
        query = query.order_by(col.asc() if order == 'asc' else col.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return {
        'items': [schema_func(item) for item in pagination.items],
        'total': pagination.total,
        'page': page,
        'pages': pagination.pages,
    }


# ---- Factory ----
@base_bp.route('/fys', methods=['GET'])
def list_factories():
    return jsonify(paginate(Factory, Factory.query, lambda f: {
        'id': f.id, 'factory_no': f.factory_no, 'factory_name': f.factory_name,
        'factory_type': f.factory_type, 'addr': f.addr
    }, { 'factory_no': Factory.factory_no, 'factory_name': Factory.factory_name, 'factory_type': Factory.factory_type }))

@base_bp.route('/fys/<int:id>', methods=['GET'])
def get_factory(id):
    f = Factory.query.get_or_404(id)
    return jsonify({'id': f.id, 'factory_no': f.factory_no, 'factory_name': f.factory_name,
                    'factory_type': f.factory_type, 'addr': f.addr})

@base_bp.route('/fys', methods=['POST'])
def create_factory():
    data = request.get_json()
    f = Factory(factory_no=data['factory_no'], factory_name=data['factory_name'],
                factory_type=data.get('factory_type'), addr=data.get('addr'))
    db.session.add(f)
    db.session.commit()
    return jsonify({'message': '创建成功', 'id': f.id}), 201

@base_bp.route('/fys/<int:id>', methods=['PUT'])
def update_factory(id):
    data = request.get_json()
    f = Factory.query.get_or_404(id)
    for key in ['factory_no','factory_name','factory_type','addr']:
        if key in data: setattr(f, key, data[key])
    db.session.commit()
    return jsonify({'message': '更新成功'})

@base_bp.route('/fys/<int:id>', methods=['DELETE'])
def delete_factory(id):
    Factory.query.get_or_404(id)
    Factory.query.filter_by(id=id).delete()
    db.session.commit()
    return jsonify({'message': '删除成功'})


# ---- Department ----
@base_bp.route('/des', methods=['GET'])
def list_departments():
    return jsonify(paginate(Department, Department.query, lambda d: {
        'id': d.id, 'dept_id': d.dept_id, 'dept_name': d.dept_name,
        'dept_type': d.dept_type, 'parent_dept': d.parent_dept, 'dept_man': d.dept_man
    }, { 'dept_id': Department.dept_id, 'dept_name': Department.dept_name, 'dept_type': Department.dept_type }))

@base_bp.route('/des/<int:id>', methods=['GET'])
def get_department(id):
    d = Department.query.get_or_404(id)
    return jsonify({'id': d.id, 'dept_id': d.dept_id, 'dept_name': d.dept_name,
                    'dept_type': d.dept_type, 'parent_dept': d.parent_dept, 'dept_man': d.dept_man})

@base_bp.route('/des', methods=['POST'])
def create_department():
    data = request.get_json()
    d = Department(dept_id=data['dept_id'], dept_name=data['dept_name'],
                   dept_type=data.get('dept_type'), parent_dept=data.get('parent_dept'),
                   dept_man=data.get('dept_man'))
    db.session.add(d)
    db.session.commit()
    return jsonify({'message': '创建成功', 'id': d.id}), 201

@base_bp.route('/des/<int:id>', methods=['PUT'])
def update_department(id):
    data = request.get_json()
    d = Department.query.get_or_404(id)
    for key in ['dept_id','dept_name','dept_type','parent_dept','dept_man']:
        if key in data: setattr(d, key, data[key])
    db.session.commit()
    return jsonify({'message': '更新成功'})

@base_bp.route('/des/<int:id>', methods=['DELETE'])
def delete_department(id):
    Department.query.get_or_404(id)
    Department.query.filter_by(id=id).delete()
    db.session.commit()
    return jsonify({'message': '删除成功'})


# ---- Staff ----
@base_bp.route('/sts', methods=['GET'])
def list_staffs():
    return jsonify(paginate(Staff, Staff.query, lambda s: {
        'id': s.id, 'staff_no': s.staff_no, 'staff_name': s.staff_name,
        'dept_id': s.dept_id, 'position': s.position, 'staff_state': s.staff_state,
        'phone': s.phone, 'email': s.email
    }, { 'staff_no': Staff.staff_no, 'staff_name': Staff.staff_name, 'dept_id': Staff.dept_id }))

@base_bp.route('/sts/<int:id>', methods=['GET'])
def get_staff(id):
    s = Staff.query.get_or_404(id)
    return jsonify({'id': s.id, 'staff_no': s.staff_no, 'staff_name': s.staff_name,
                    'dept_id': s.dept_id, 'position': s.position, 'staff_state': s.staff_state,
                    'phone': s.phone, 'email': s.email})

@base_bp.route('/sts', methods=['POST'])
def create_staff():
    data = request.get_json()
    s = Staff(**{k: data[k] for k in ['staff_no','staff_name','dept_id','position','staff_state','phone','email'] if k in data})
    db.session.add(s)
    db.session.commit()
    return jsonify({'message': '创建成功', 'id': s.id}), 201

@base_bp.route('/sts/<int:id>', methods=['PUT'])
def update_staff(id):
    data = request.get_json()
    s = Staff.query.get_or_404(id)
    for key in ['staff_no','staff_name','dept_id','position','staff_state','phone','email']:
        if key in data: setattr(s, key, data[key])
    db.session.commit()
    return jsonify({'message': '更新成功'})

@base_bp.route('/sts/<int:id>', methods=['DELETE'])
def delete_staff(id):
    Staff.query.get_or_404(id)
    Staff.query.filter_by(id=id).delete()
    db.session.commit()
    return jsonify({'message': '删除成功'})


# ---- Approve Code ----
@base_bp.route('/aps', methods=['GET'])
def list_approve_codes():
    return jsonify(paginate(ApproveCode, ApproveCode.query, lambda a: {
        'id': a.id, 'approve_code_no': a.approve_code_no,
        'approve_name': a.approve_name, 'approve_type': a.approve_type
    }, { 'approve_code_no': ApproveCode.approve_code_no, 'approve_name': ApproveCode.approve_name, 'approve_type': ApproveCode.approve_type }))

@base_bp.route('/aps/<int:id>', methods=['GET'])
def get_approve_code(id):
    a = ApproveCode.query.get_or_404(id)
    return jsonify({'id': a.id, 'approve_code_no': a.approve_code_no,
                    'approve_name': a.approve_name, 'approve_type': a.approve_type})

@base_bp.route('/aps', methods=['POST'])
def create_approve_code():
    data = request.get_json()
    a = ApproveCode(approve_code_no=data['approve_code_no'],
                    approve_name=data['approve_name'],
                    approve_type=data.get('approve_type'))
    db.session.add(a)
    db.session.commit()
    return jsonify({'message': '创建成功', 'id': a.id}), 201

@base_bp.route('/aps/<int:id>', methods=['PUT'])
def update_approve_code(id):
    data = request.get_json()
    a = ApproveCode.query.get_or_404(id)
    for key in ['approve_code_no','approve_name','approve_type']:
        if key in data: setattr(a, key, data[key])
    db.session.commit()
    return jsonify({'message': '更新成功'})

@base_bp.route('/aps/<int:id>', methods=['DELETE'])
def delete_approve_code(id):
    ApproveCode.query.get_or_404(id)
    ApproveCode.query.filter_by(id=id).delete()
    db.session.commit()
    return jsonify({'message': '删除成功'})


# ---- Approver ----
@base_bp.route('/avs', methods=['GET'])
def list_approvers():
    return jsonify(paginate(Approver, Approver.query, lambda a: {
        'id': a.id, 'approve_code_no': a.approve_code_no,
        'approver_no': a.approver_no, 'approver_name': a.approver_name,
        'approve_order': a.approve_order
    }, { 'approver_no': Approver.approver_no, 'approver_name': Approver.approver_name, 'approve_code_no': Approver.approve_code_no }))

@base_bp.route('/avs/<int:id>', methods=['GET'])
def get_approver(id):
    a = Approver.query.get_or_404(id)
    return jsonify({'id': a.id, 'approve_code_no': a.approve_code_no,
                    'approver_no': a.approver_no, 'approver_name': a.approver_name,
                    'approve_order': a.approve_order})

@base_bp.route('/avs', methods=['POST'])
def create_approver():
    data = request.get_json()
    a = Approver(**{k: data[k] for k in ['approve_code_no','approver_no','approver_name','approve_order'] if k in data})
    db.session.add(a)
    db.session.commit()
    return jsonify({'message': '创建成功', 'id': a.id}), 201

@base_bp.route('/avs/<int:id>', methods=['PUT'])
def update_approver(id):
    data = request.get_json()
    a = Approver.query.get_or_404(id)
    for key in ['approve_code_no','approver_no','approver_name','approve_order']:
        if key in data: setattr(a, key, data[key])
    db.session.commit()
    return jsonify({'message': '更新成功'})

@base_bp.route('/avs/<int:id>', methods=['DELETE'])
def delete_approver(id):
    Approver.query.get_or_404(id)
    Approver.query.filter_by(id=id).delete()
    db.session.commit()
    return jsonify({'message': '删除成功'})

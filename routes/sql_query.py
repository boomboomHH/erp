"""
SQL 查询工具 — 在线执行 SELECT 语句查看数据
"""
from flask import Blueprint, request, jsonify
from sqlalchemy import text
from models import db

sql_bp = Blueprint('sql_query', __name__)


@sql_bp.route('/sql/run', methods=['POST'])
def run_sql():
    data = request.get_json()
    sql = (data.get('sql') or '').strip()
    if not sql:
        return jsonify({'error': 'SQL 不能为空'}), 400

    # 安全限制：只允许 SELECT / SHOW / DESCRIBE / EXPLAIN
    upper = sql.upper().lstrip()
    allowed = ('SELECT', 'SHOW', 'DESCRIBE', 'EXPLAIN', 'DESC', 'CALL')
    if not any(upper.startswith(p) for p in allowed):
        return jsonify({'error': '仅允许 SELECT / SHOW / DESCRIBE / CALL 语句'}), 403

    try:
        result = db.session.execute(text(sql))
        if result.returns_rows:
            columns = list(result.keys())
            rows = [list(row) for row in result.fetchall()]
            return jsonify({'columns': columns, 'rows': rows, 'count': len(rows)})
        else:
            db.session.commit()
            return jsonify({'columns': [], 'rows': [], 'count': 0, 'message': '执行成功（无返回行）'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@sql_bp.route('/sql/tables', methods=['GET'])
def list_tables():
    """列出所有表名和行数"""
    try:
        result = db.session.execute(text("SHOW TABLES"))
        tables = []
        for row in result.fetchall():
            tname = row[0]
            cnt = db.session.execute(text(f"SELECT COUNT(*) FROM `{tname}`")).scalar()
            tables.append({'name': tname, 'rows': cnt})
        return jsonify({'tables': tables})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

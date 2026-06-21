"""
Flask ERP 应用工厂
注册 8 个模块蓝图，提供首页与数据驾驶舱路由
"""
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from config import config_map
from models import db


def create_app(config_name='default'):
    """Flask 工厂模式"""
    app = Flask(__name__)
    app.config.from_object(config_map[config_name])

    # 初始化扩展
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # 注册蓝图（8 个模块 + 数据驾驶舱 API）
    from routes.base import base_bp
    from routes.inventory import inventory_bp
    from routes.sales import sales_bp
    from routes.engineering import engineering_bp
    from routes.production import production_bp
    from routes.quality import quality_bp
    from routes.equipment import equipment_bp
    from routes.dashboard_api import dashboard_bp
    from routes.sql_query import sql_bp

    app.register_blueprint(base_bp, url_prefix='/api')
    app.register_blueprint(inventory_bp, url_prefix='/api')
    app.register_blueprint(sales_bp, url_prefix='/api')
    app.register_blueprint(engineering_bp, url_prefix='/api')
    app.register_blueprint(production_bp, url_prefix='/api')
    app.register_blueprint(quality_bp, url_prefix='/api')
    app.register_blueprint(equipment_bp, url_prefix='/api')
    app.register_blueprint(dashboard_bp, url_prefix='/api')
    app.register_blueprint(sql_bp, url_prefix='/api')

    # 首页 —— 数据驾驶舱
    @app.route('/')
    def index():
        return render_template('dashboard.html')

    # 模块页面路由
    @app.route('/dashboard')
    def dashboard():
        return render_template('dashboard.html')

    @app.route('/base')
    def base_page():
        return render_template('base_module.html')

    @app.route('/inventory')
    def inventory_page():
        return render_template('inventory.html')

    @app.route('/sales')
    def sales_page():
        return render_template('sales.html')

    @app.route('/engineering')
    def engineering_page():
        return render_template('engineering.html')

    @app.route('/production')
    def production_page():
        return render_template('production.html')

    @app.route('/quality')
    def quality_page():
        return render_template('quality.html')

    @app.route('/equipment')
    def equipment_page():
        return render_template('equipment.html')

    @app.route('/sql-query')
    def sql_query_page():
        return render_template('sql_query.html')

    # Health check
    @app.route('/api/health')
    def health():
        return jsonify({'status': 'ok', 'message': 'ERP System running'})

    return app


if __name__ == '__main__':
    application = create_app('development')
    application.run(host='0.0.0.0', port=5000, debug=True)

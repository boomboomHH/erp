# ERP 企业资源计划系统

基于 Flask + Bootstrap5 + MySQL 的制造企业资源计划系统，用于《工业互联网平台》课程设计。

## 功能模块

- 数据控制中心（工厂/部门/员工/审批管理）
- 数据驾驶舱（ECharts 可视化大屏）
- 存货控制 / 销售控制
- 智能工程 / 生产控制
- 品质控制 / 设备管理
- SQL 查询控制台

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端 | Flask 3 + SQLAlchemy + PyMySQL |
| 前端 | Bootstrap 5 + ECharts + Jinja2 |
| 数据库 | MySQL 8.0 |
| 部署 | 阿里云 ECS + Ubuntu 22.04 + Nginx + Gunicorn |

## 快速开始

```bash
pip install -r requirements.txt
python app.py
```

访问 http://47.119.183.113:5000

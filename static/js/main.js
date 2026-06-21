/**
 * ERP System — 通用前端逻辑 (Bootstrap 5 + jQuery)
 * 提供全局增删改查模态框操作
 */

const API_BASE = '/api';

/* ================================================================
   通用 Modal 表单操作
   ================================================================ */

/**
 * 打开新增模态框
 * @param {string} title      模态框标题
 * @param {string} formHtml   表单 HTML
 * @param {Function} onSave   保存回调(formData)
 */
function openCreateModal(title, formHtml, onSave) {
    const modalEl = document.getElementById('formModal');
    const modal = new bootstrap.Modal(modalEl);
    document.getElementById('formModalLabel').textContent = title;
    document.getElementById('formModalBody').innerHTML = formHtml;
    document.getElementById('formModalSaveBtn').onclick = async () => {
        const form = document.getElementById('entityForm');
        if (!form.checkValidity()) {
            form.reportValidity();
            return;
        }
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        await onSave(data);
        modal.hide();
    };
    modal.show();
}

/**
 * 打开编辑模态框
 * @param {string} title      模态框标题
 * @param {string} formHtml   预填表单 HTML
 * @param {Function} onSave   保存回调(formData)
 */
function openEditModal(title, formHtml, onSave) {
    openCreateModal(title, `<form id="entityForm">${formHtml}</form>`, onSave);  // 复用逻辑，包裹form标签
}

/**
 * 删除确认
 * @param {string} title   提示标题
 * @param {string} message 提示消息
 * @param {Function} onConfirm 确认回调
 */
function confirmDelete(title, message, onConfirm) {
    document.getElementById('confirmModalLabel').textContent = title;
    document.getElementById('confirmModalBody').textContent = message;
    const modal = new bootstrap.Modal(document.getElementById('confirmModal'));
    document.getElementById('confirmModalOkBtn').onclick = async () => {
        await onConfirm();
        modal.hide();
    };
    modal.show();
}

/* ================================================================
   通用 API 请求封装
   ================================================================ */
async function apiGet(url, params = {}) {
    const query = new URLSearchParams(params).toString();
    const resp = await fetch(`${API_BASE}${url}${query ? '?' + query : ''}`);
    return resp.json();
}

async function apiPost(url, data = {}) {
    const resp = await fetch(`${API_BASE}${url}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
    });
    return resp.json();
}

async function apiPut(url, data = {}) {
    const resp = await fetch(`${API_BASE}${url}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
    });
    return resp.json();
}

async function apiDelete(url) {
    const resp = await fetch(`${API_BASE}${url}`, { method: 'DELETE' });
    return resp.json();
}

/* ================================================================
   通用表格渲染
   ================================================================ */

/**
 * 渲染分页表格
 * @param {string} tbodySelector  tbody 选择器
 * @param {Array}  rows           数据行
 * @param {Function} rowRenderer  行渲染函数(row, index) => HTML
 * @param {object} pagination     分页信息 {page, total, pages}
 * @param {string} paginationSelector 分页容器选择器
 * @param {Function} onPageChange 页码切换回调(page)
 */
function renderTable(tbodySelector, rows, rowRenderer, pagination, paginationSelector, onPageChange) {
    const tbody = document.querySelector(tbodySelector);
    tbody.innerHTML = rows.map(rowRenderer).join('');

    const pagDiv = document.querySelector(paginationSelector);
    if (pagination && pagination.pages > 1) {
        let html = '';
        for (let i = 1; i <= pagination.pages; i++) {
            html += `<li class="page-item ${i === pagination.page ? 'active' : ''}">
                <a class="page-link" href="#" data-page="${i}">${i}</a>
            </li>`;
        }
        pagDiv.innerHTML = html;
        pagDiv.querySelectorAll('a.page-link').forEach(a => {
            a.addEventListener('click', (e) => {
                e.preventDefault();
                const p = parseInt(a.dataset.page);
                onPageChange(p);
            });
        });
    } else {
        pagDiv.innerHTML = '';
    }
}

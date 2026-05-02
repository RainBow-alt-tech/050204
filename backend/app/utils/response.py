import logging
from flask import jsonify, request, g
from functools import wraps
from datetime import datetime

logger = logging.getLogger(__name__)

def api_response(data=None, message='操作成功', code=200, total=None, pages=None, current_page=None):
    response = {
        'code': code,
        'message': message,
        'timestamp': datetime.now().isoformat()
    }
    
    if data is not None:
        response['data'] = data
    
    pagination = {}
    if total is not None:
        pagination['total'] = total
    if pages is not None:
        pagination['pages'] = pages
    if current_page is not None:
        pagination['current_page'] = current_page
    
    if pagination:
        response['pagination'] = pagination
    
    return jsonify(response), code

def api_error(message='操作失败', code=400, errors=None):
    response = {
        'code': code,
        'message': message,
        'timestamp': datetime.now().isoformat()
    }
    
    if errors is not None:
        response['errors'] = errors
    
    return jsonify(response), code

def log_request(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = datetime.now()
        g.start_time = start_time
        
        try:
            response = f(*args, **kwargs)
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds() * 1000
            
            user_id = getattr(g, 'user_id', 'anonymous')
            method = request.method
            path = request.path
            
            status_code = 200
            if isinstance(response, tuple):
                status_code = response[1]
            
            logger.info(
                f'[API] {method} {path} - User: {user_id} - Status: {status_code} - Duration: {duration:.2f}ms'
            )
            
            return response
        except Exception as e:
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds() * 1000
            
            user_id = getattr(g, 'user_id', 'anonymous')
            method = request.method
            path = request.path
            
            logger.error(
                f'[API ERROR] {method} {path} - User: {user_id} - Error: {str(e)} - Duration: {duration:.2f}ms',
                exc_info=True
            )
            raise
    
    return decorated_function

def validate_required(fields):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            data = request.get_json(silent=True) or {}
            missing = []
            
            for field in fields:
                if isinstance(field, tuple):
                    field_name, field_type = field
                    if field_name not in data:
                        missing.append(field_name)
                    elif data[field_name] is not None and not isinstance(data[field_name], field_type):
                        return api_error(f'字段 {field_name} 类型错误，应为 {field_type.__name__}', 400)
                else:
                    if field not in data:
                        missing.append(field)
            
            if missing:
                return api_error(f'缺少必填字段: {", ".join(missing)}', 400)
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def validate_page_params(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            page = request.args.get('page', 1)
            per_page = request.args.get('per_page', 10)
            
            page = int(page) if page else 1
            per_page = int(per_page) if per_page else 10
            
            if page < 1:
                page = 1
            if per_page < 1:
                per_page = 10
            if per_page > 100:
                per_page = 100
            
            g.page = page
            g.per_page = per_page
            
            return f(*args, **kwargs)
        except (TypeError, ValueError):
            return api_error('分页参数格式错误', 400)
    
    return decorated_function

class BusinessException(Exception):
    def __init__(self, message, code=400, errors=None):
        self.message = message
        self.code = code
        self.errors = errors or {}
        super().__init__(self.message)

class ValidationException(BusinessException):
    def __init__(self, message='参数校验失败', errors=None):
        super().__init__(message, code=400, errors=errors)

class ResourceNotFoundException(BusinessException):
    def __init__(self, message='资源不存在'):
        super().__init__(message, code=404)

class AuthorizationException(BusinessException):
    def __init__(self, message='无权限访问'):
        super().__init__(message, code=403)

class AuthenticationException(BusinessException):
    def __init__(self, message='认证失败'):
        super().__init__(message, code=401)

class DuplicateResourceException(BusinessException):
    def __init__(self, message='资源已存在'):
        super().__init__(message, code=409)

class InvalidOperationException(BusinessException):
    def __init__(self, message='操作无效'):
        super().__init__(message, code=400)

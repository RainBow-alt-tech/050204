import re
from datetime import datetime
from typing import Optional, Dict, Any
from .exceptions import ValidationException

class Validator:
    @staticmethod
    def validate_phone(phone: str) -> bool:
        if not phone:
            return True
        pattern = r'^1[3-9]\d{9}$'
        return bool(re.match(pattern, phone))
    
    @staticmethod
    def validate_email(email: str) -> bool:
        if not email:
            return True
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_id_card(id_card: str) -> bool:
        if not id_card:
            return True
        pattern = r'^[1-9]\d{5}(18|19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]$'
        return bool(re.match(pattern, id_card))
    
    @staticmethod
    def validate_required(value: Any, field_name: str) -> None:
        if value is None or value == '' or (isinstance(value, list) and len(value) == 0):
            raise ValidationException(f'{field_name} 不能为空')
    
    @staticmethod
    def validate_length(value: str, field_name: str, min_len: int = 0, max_len: int = None) -> None:
        if value is None:
            return
        
        if len(value) < min_len:
            raise ValidationException(f'{field_name} 长度不能少于 {min_len} 个字符')
        
        if max_len is not None and len(value) > max_len:
            raise ValidationException(f'{field_name} 长度不能超过 {max_len} 个字符')
    
    @staticmethod
    def validate_range(value: float, field_name: str, min_val: float = None, max_val: float = None) -> None:
        if value is None:
            return
        
        if min_val is not None and value < min_val:
            raise ValidationException(f'{field_name} 不能小于 {min_val}')
        
        if max_val is not None and value > max_val:
            raise ValidationException(f'{field_name} 不能大于 {max_val}')
    
    @staticmethod
    def validate_enum(value: Any, field_name: str, valid_values: list) -> None:
        if value is None:
            return
        
        if value not in valid_values:
            raise ValidationException(f'{field_name} 必须是 {valid_values} 之一')
    
    @staticmethod
    def validate_date(date_str: str, field_name: str) -> Optional[datetime]:
        if not date_str:
            return None
        
        try:
            return datetime.fromisoformat(date_str)
        except ValueError:
            raise ValidationException(f'{field_name} 日期格式错误，应为 YYYY-MM-DD')
    
    @staticmethod
    def validate_positive(value: float, field_name: str, allow_zero: bool = False) -> None:
        if value is None:
            return
        
        if allow_zero:
            if value < 0:
                raise ValidationException(f'{field_name} 不能为负数')
        else:
            if value <= 0:
                raise ValidationException(f'{field_name} 必须大于 0')

class UserValidator:
    @staticmethod
    def validate_create(data: Dict[str, Any]) -> None:
        Validator.validate_required(data.get('username'), '用户名')
        Validator.validate_length(data.get('username'), '用户名', min_len=3, max_len=50)
        
        Validator.validate_required(data.get('real_name'), '姓名')
        Validator.validate_length(data.get('real_name'), '姓名', max_len=50)
        
        Validator.validate_required(data.get('role_id'), '角色')
        
        if data.get('phone') and not Validator.validate_phone(data.get('phone')):
            raise ValidationException('手机号格式错误')
        
        if data.get('email') and not Validator.validate_email(data.get('email')):
            raise ValidationException('邮箱格式错误')
        
        if data.get('password'):
            Validator.validate_length(data.get('password'), '密码', min_len=6, max_len=50)

class OwnerValidator:
    @staticmethod
    def validate_create(data: Dict[str, Any]) -> None:
        Validator.validate_required(data.get('name'), '业主姓名')
        Validator.validate_length(data.get('name'), '业主姓名', max_len=50)
        
        Validator.validate_required(data.get('phone'), '手机号')
        if not Validator.validate_phone(data.get('phone')):
            raise ValidationException('手机号格式错误')
        
        if data.get('id_card') and not Validator.validate_id_card(data.get('id_card')):
            raise ValidationException('身份证号格式错误')
        
        if data.get('email') and not Validator.validate_email(data.get('email')):
            raise ValidationException('邮箱格式错误')
        
        Validator.validate_enum(data.get('gender'), '性别', ['男', '女', None])
        Validator.validate_enum(data.get('status'), '状态', ['active', 'inactive', None])

class BillValidator:
    @staticmethod
    def validate_create(data: Dict[str, Any]) -> None:
        Validator.validate_required(data.get('bill_type'), '账单类型')
        Validator.validate_enum(data.get('bill_type'), '账单类型', 
                                 ['property', 'water', 'electricity', 'gas', 'parking', 'service', 'other'])
        
        Validator.validate_required(data.get('billing_month'), '账期')
        pattern = r'^\d{4}-\d{2}$'
        if not re.match(pattern, data.get('billing_month', '')):
            raise ValidationException('账期格式错误，应为 YYYY-MM')
        
        Validator.validate_required(data.get('amount'), '金额')
        Validator.validate_positive(data.get('amount'), '金额')

class WorkOrderValidator:
    @staticmethod
    def validate_create(data: Dict[str, Any]) -> None:
        Validator.validate_required(data.get('order_type'), '工单类型')
        Validator.validate_enum(data.get('order_type'), '工单类型',
                                 ['repair', 'complaint', 'suggestion', 'service', 'other'])
        
        Validator.validate_required(data.get('title'), '工单标题')
        Validator.validate_length(data.get('title'), '工单标题', max_len=200)
        
        Validator.validate_enum(data.get('priority'), '优先级',
                                 ['urgent', 'high', 'normal', 'low', None])

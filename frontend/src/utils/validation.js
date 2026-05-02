export const required = (message = '此字段为必填项') => {
  return (value) => {
    if (value === undefined || value === null || value === '' || (Array.isArray(value) && value.length === 0)) {
      return { valid: false, message }
    }
    return { valid: true }
  }
}

export const minLength = (min, message) => {
  return (value) => {
    if (!value || value.length >= min) {
      return { valid: true }
    }
    return { valid: false, message: message || `长度不能少于 ${min} 个字符` }
  }
}

export const maxLength = (max, message) => {
  return (value) => {
    if (!value || value.length <= max) {
      return { valid: true }
    }
    return { valid: false, message: message || `长度不能超过 ${max} 个字符` }
  }
}

export const pattern = (regex, message = '格式不正确') => {
  return (value) => {
    if (!value || regex.test(value)) {
      return { valid: true }
    }
    return { valid: false, message }
  }
}

export const phone = (message = '请输入正确的手机号') => {
  return pattern(/^1[3-9]\d{9}$/, message)
}

export const email = (message = '请输入正确的邮箱地址') => {
  return pattern(/^[\w\.-]+@[\w\.-]+\.\w+$/, message)
}

export const idCard = (message = '请输入正确的身份证号') => {
  return pattern(/^[1-9]\d{5}(18|19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]$/, message)
}

export const positiveNumber = (message = '请输入正数') => {
  return (value) => {
    const num = Number(value)
    if (value === '' || value === null || value === undefined) {
      return { valid: true }
    }
    if (isNaN(num) || num <= 0) {
      return { valid: false, message }
    }
    return { valid: true }
  }
}

export const number = (message = '请输入数字') => {
  return (value) => {
    if (value === '' || value === null || value === undefined) {
      return { valid: true }
    }
    if (isNaN(Number(value))) {
      return { valid: false, message }
    }
    return { valid: true }
  }
}

export const min = (minValue, message) => {
  return (value) => {
    if (value === '' || value === null || value === undefined) {
      return { valid: true }
    }
    const num = Number(value)
    if (num >= minValue) {
      return { valid: true }
    }
    return { valid: false, message: message || `不能小于 ${minValue}` }
  }
}

export const max = (maxValue, message) => {
  return (value) => {
    if (value === '' || value === null || value === undefined) {
      return { valid: true }
    }
    const num = Number(value)
    if (num <= maxValue) {
      return { valid: true }
    }
    return { valid: false, message: message || `不能大于 ${maxValue}` }
  }
}

export function useForm(formData, rules = {}) {
  const errors = {}
  const touched = {}

  function validateField(fieldName, value) {
    const fieldRules = rules[fieldName] || []
    
    if (fieldRules.length === 0) {
      return { valid: true, messages: [] }
    }

    const messages = []
    for (const rule of fieldRules) {
      const result = rule(value)
      if (!result.valid) {
        messages.push(result.message)
      }
    }

    return {
      valid: messages.length === 0,
      messages
    }
  }

  function validate() {
    let isValid = true
    const newErrors = {}

    for (const fieldName in rules) {
      const result = validateField(fieldName, formData[fieldName])
      touched[fieldName] = true
      
      if (!result.valid) {
        isValid = false
        newErrors[fieldName] = result.messages[0]
      } else {
        newErrors[fieldName] = null
      }
    }

    Object.assign(errors, newErrors)
    return isValid
  }

  function setFieldTouched(fieldName) {
    touched[fieldName] = true
  }

  function setFieldError(fieldName, message) {
    errors[fieldName] = message
  }

  function clearErrors() {
    for (const key in errors) {
      errors[key] = null
    }
  }

  function reset() {
    for (const key in formData) {
      formData[key] = null
    }
    clearErrors()
    for (const key in touched) {
      touched[key] = false
    }
  }

  function getError(fieldName) {
    if (!touched[fieldName]) return null
    return errors[fieldName]
  }

  return {
    errors,
    touched,
    validate,
    validateField,
    setFieldTouched,
    setFieldError,
    clearErrors,
    reset,
    getError
  }
}

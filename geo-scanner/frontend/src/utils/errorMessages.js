/**
 * Error Messages - Standardized user-friendly error messages
 * Maps technical errors to helpful user messages
 */

// ============================================================================
// Error Message Mappings
// ============================================================================

export const ERROR_MESSAGES = {
  // Network Errors
  NETWORK_ERROR: "Unable to connect to the server. Please check your internet connection and try again.",
  TIMEOUT_ERROR: "The request is taking longer than expected. Please try again.",
  OFFLINE: "You appear to be offline. Please check your internet connection.",
  
  // API Errors
  API_ERROR: "Something went wrong with our service. Please try again in a moment.",
  RATE_LIMIT: "Too many requests. Please wait a moment and try again.",
  SERVER_ERROR: "Our servers are having issues. We're working on it!",
  NOT_FOUND: "The requested resource was not found.",
  UNAUTHORIZED: "You don't have permission to access this resource.",
  
  // Validation Errors
  INVALID_URL: "Please enter a valid website URL (e.g., https://example.com)",
  INVALID_EMAIL: "Please enter a valid email address",
  REQUIRED_FIELD: "This field is required",
  TOO_SHORT: "This input is too short",
  TOO_LONG: "This input is too long",
  
  // Scan Errors
  SCAN_NOT_FOUND: "Scan not found. It may have expired or been deleted.",
  SCAN_FAILED: "The scan encountered an error. Please try again.",
  SCAN_TIMEOUT: "The scan is taking longer than expected. We'll email you when it's ready.",
  
  // Email Errors
  EMAIL_SEND_FAILED: "Failed to send email. Please check your email address.",
  INVALID_RECIPIENT: "Invalid recipient email address.",
  
  // API Key Errors
  OPENAI_ERROR: "Unable to generate AI content. Please try again.",
  ANTHROPIC_ERROR: "Claude AI is temporarily unavailable. Please try again.",
  PERPLEXITY_ERROR: "Search AI is temporarily unavailable. Please try again.",
  
  // Generic
  UNKNOWN_ERROR: "An unexpected error occurred. Please try again.",
}

// ============================================================================
// Error Type Detection
// ============================================================================

export function getErrorMessage(error) {
  // Handle different error types
  if (!error) {
    return ERROR_MESSAGES.UNKNOWN_ERROR
  }
  
  // Check if offline
  if (!navigator.onLine) {
    return ERROR_MESSAGES.OFFLINE
  }
  
  // Network errors
  if (error.code === 'ECONNABORTED' || error.message?.includes('timeout')) {
    return ERROR_MESSAGES.TIMEOUT_ERROR
  }
  
  if (error.code === 'ERR_NETWORK' || error.message?.includes('Network Error')) {
    return ERROR_MESSAGES.NETWORK_ERROR
  }
  
  // HTTP status codes
  if (error.response) {
    const status = error.response.status
    
    switch (status) {
      case 400:
        return error.response.data?.message || "Invalid request. Please check your input."
      case 401:
        return ERROR_MESSAGES.UNAUTHORIZED
      case 404:
        return ERROR_MESSAGES.NOT_FOUND
      case 422:
        return formatValidationErrors(error.response.data?.errors)
      case 429:
        return ERROR_MESSAGES.RATE_LIMIT
      case 500:
      case 502:
      case 503:
        return ERROR_MESSAGES.SERVER_ERROR
      default:
        return error.response.data?.message || ERROR_MESSAGES.API_ERROR
    }
  }
  
  // Custom error messages
  if (error.message) {
    // Check for specific error patterns
    if (error.message.includes('URL')) {
      return ERROR_MESSAGES.INVALID_URL
    }
    if (error.message.includes('email')) {
      return ERROR_MESSAGES.INVALID_EMAIL
    }
    if (error.message.includes('scan') && error.message.includes('not found')) {
      return ERROR_MESSAGES.SCAN_NOT_FOUND
    }
    
    // Return the error message if it's user-friendly
    if (error.message.length < 200 && !error.message.includes('Error:')) {
      return error.message
    }
  }
  
  return ERROR_MESSAGES.UNKNOWN_ERROR
}

// ============================================================================
// Validation Error Formatter
// ============================================================================

function formatValidationErrors(errors) {
  if (!errors || !Array.isArray(errors)) {
    return "Please check your input and try again."
  }
  
  if (errors.length === 1) {
    const error = errors[0]
    return `${error.field}: ${error.message}`
  }
  
  return `Please fix the following errors:\n${errors.map(e => `• ${e.field}: ${e.message}`).join('\n')}`
}

// ============================================================================
// Form Validation
// ============================================================================

export const VALIDATION_RULES = {
  email: {
    pattern: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
    message: ERROR_MESSAGES.INVALID_EMAIL,
  },
  url: {
    pattern: /^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$/,
    message: ERROR_MESSAGES.INVALID_URL,
  },
  required: {
    test: (value) => value && value.trim().length > 0,
    message: ERROR_MESSAGES.REQUIRED_FIELD,
  },
  minLength: (min) => ({
    test: (value) => value && value.length >= min,
    message: `Must be at least ${min} characters`,
  }),
  maxLength: (max) => ({
    test: (value) => !value || value.length <= max,
    message: `Must be no more than ${max} characters`,
  }),
}

/**
 * Validate a field value
 * @param {string} value - Value to validate
 * @param {Array} rules - Array of validation rules
 * @returns {string|null} Error message or null if valid
 */
export function validateField(value, rules = []) {
  for (const rule of rules) {
    if (rule.pattern && !rule.pattern.test(value)) {
      return rule.message
    }
    if (rule.test && !rule.test(value)) {
      return rule.message
    }
  }
  return null
}

/**
 * Validate an entire form
 * @param {Object} formData - Form data to validate
 * @param {Object} validationSchema - Validation rules for each field
 * @returns {Object} Validation errors or empty object
 */
export function validateForm(formData, validationSchema) {
  const errors = {}
  
  for (const [field, rules] of Object.entries(validationSchema)) {
    const value = formData[field]
    const error = validateField(value, rules)
    if (error) {
      errors[field] = error
    }
  }
  
  return errors
}

// ============================================================================
// Error Retry Logic
// ============================================================================

export async function retryOperation(
  operation,
  maxAttempts = 3,
  delay = 1000,
  backoff = 2
) {
  let lastError
  
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      return await operation()
    } catch (error) {
      lastError = error
      
      if (attempt < maxAttempts) {
        console.warn(`Attempt ${attempt} failed, retrying in ${delay}ms...`)
        await new Promise(resolve => setTimeout(resolve, delay))
        delay *= backoff
      }
    }
  }
  
  throw lastError
}

// ============================================================================
// Offline Detection
// ============================================================================

export function isOnline() {
  return navigator.onLine
}

export function setupOfflineDetection(onOffline, onOnline) {
  window.addEventListener('offline', onOffline)
  window.addEventListener('online', onOnline)
  
  return () => {
    window.removeEventListener('offline', onOffline)
    window.removeEventListener('online', onOnline)
  }
}

// ============================================================================
// Error Reporting (Optional - for production)
// ============================================================================

export function reportError(error, context = {}) {
  // In production, you might want to send errors to a service like Sentry
  console.error('Error reported:', {
    message: error.message,
    stack: error.stack,
    context,
    timestamp: new Date().toISOString(),
    userAgent: navigator.userAgent,
  })
  
  // TODO: Integrate with error tracking service (Sentry, etc.)
  // if (window.Sentry) {
  //   window.Sentry.captureException(error, { extra: context })
  // }
}

// ============================================================================
// User-Friendly Error Helper
// ============================================================================

export function handleError(error, options = {}) {
  const {
    showToast = true,
    logToConsole = true,
    reportToService = false,
    fallbackMessage = ERROR_MESSAGES.UNKNOWN_ERROR,
  } = options
  
  const userMessage = getErrorMessage(error) || fallbackMessage
  
  if (logToConsole) {
    console.error('Error occurred:', error)
  }
  
  if (showToast && window.toast) {
    window.toast.error(userMessage)
  }
  
  if (reportToService) {
    reportError(error, { userMessage })
  }
  
  return userMessage
}

export default {
  ERROR_MESSAGES,
  getErrorMessage,
  validateField,
  validateForm,
  retryOperation,
  isOnline,
  setupOfflineDetection,
  reportError,
  handleError,
  VALIDATION_RULES,
}



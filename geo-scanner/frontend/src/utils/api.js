/**
 * API Utility - Centralized API calls for GEO Scanner
 * Handles all backend communication with error handling and loading states
 */
import axios from 'axios'
import { handleError, isOnline } from './errorMessages'

// Configure axios instance
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  timeout: 30000, // 30 second timeout
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor for logging (optional)
api.interceptors.request.use(
  (config) => {
    console.log(`API Request: ${config.method.toUpperCase()} ${config.url}`)
    return config
  },
  (error) => {
    console.error('API Request Error:', error)
    return Promise.reject(error)
  }
)

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    console.log(`API Response: ${response.status} ${response.config.url}`)
    return response
  },
  (error) => {
    // Check if offline
    if (!isOnline()) {
      error.message = 'You appear to be offline. Please check your internet connection.'
    }
    
    // Use centralized error handler
    handleError(error, {
      showToast: true,
      logToConsole: true,
      reportToService: false,
    })
    
    throw error
  }
)

/**
 * Initialize a new scan
 * @param {Object} data - Scan initialization data
 * @param {string} data.website_url - Website URL to scan
 * @param {string} data.company_name - Company name
 * @param {string} data.contact_email - Contact email
 * @param {string} data.contact_name - Contact person name
 * @param {string} data.industry - Industry (optional)
 * @returns {Promise<Object>} Scan object with scan_id
 */
export const initScan = async (data) => {
  try {
    const response = await api.post('/api/scan/init', {
      website_url: data.websiteUrl || data.website_url,
      company_name: data.companyName || data.company_name,
      contact_email: data.contactEmail || data.contact_email,
      contact_name: data.contactName || data.contact_name,
      industry: data.industry || '',
    })
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Get scan status and results
 * @param {string} scanId - Scan ID
 * @returns {Promise<Object>} Scan status and progress
 */
export const getScanStatus = async (scanId) => {
  try {
    const response = await api.get(`/api/scan/${scanId}`)
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Get complete scan results
 * @param {string} scanId - Scan ID
 * @returns {Promise<Object>} Complete scan results
 */
export const getScanResults = async (scanId) => {
  try {
    const response = await api.get(`/api/scan/${scanId}/results`)
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Update scan description
 * @param {string} scanId - Scan ID
 * @param {string} description - Updated business description
 * @returns {Promise<Object>} Updated scan data
 */
export const updateDescription = async (scanId, description) => {
  try {
    const response = await api.post(`/api/scan/${scanId}/description`, {
      description,
    })
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Update scan competitors
 * @param {string} scanId - Scan ID
 * @param {Array<string>} competitors - List of competitor names
 * @returns {Promise<Object>} Updated scan data
 */
export const updateCompetitors = async (scanId, competitors) => {
  try {
    const response = await api.post(`/api/scan/${scanId}/competitors`, {
      competitors,
    })
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Generate final report and trigger scan
 * @param {string} scanId - Scan ID
 * @returns {Promise<Object>} Generation status
 */
export const generateReport = async (scanId) => {
  try {
    const response = await api.post(`/api/scan/${scanId}/generate`)
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Health check
 * @returns {Promise<Object>} API health status
 */
export const healthCheck = async () => {
  try {
    const response = await api.get('/api/health')
    return response.data
  } catch (error) {
    throw error
  }
}

/**
 * Generic wrapper for API calls with loading state
 * @param {Function} apiCall - API function to call
 * @param {Function} setLoading - Loading state setter
 * @param {Function} setError - Error state setter
 * @returns {Function} Wrapped function
 */
export const withLoadingAndError = (apiCall, setLoading, setError) => {
  return async (...args) => {
    try {
      setLoading(true)
      setError(null)
      const result = await apiCall(...args)
      return result
    } catch (error) {
      setError(error.message)
      throw error
    } finally {
      setLoading(false)
    }
  }
}

export default api


import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Add token to requests
api.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Handle authentication errors
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export default {
  // Auth
  async login(email, password) {
    const formData = new FormData()
    formData.append('username', email)
    formData.append('password', password)
    
    const response = await axios.post(`${API_BASE_URL}/auth/login`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    return response.data
  },

  async register(email, fullName, password) {
    const response = await api.post('/auth/register', {
      email,
      full_name: fullName,
      password
    })
    return response.data
  },

  async getCurrentDoctor() {
    const response = await api.get('/auth/me')
    return response.data
  },

  // Diagnosis
  async searchDiagnosis(searchTerm = '') {
    const response = await api.get('/diagnosis', {
      params: { search: searchTerm }
    })
    return response.data
  },

  // Consultations
  async createConsultation(consultationData) {
    const response = await api.post('/consultation', consultationData)
    return response.data
  },

  async getConsultations(params = {}) {
    const response = await api.get('/consultation', { params })
    return response.data
  }
}

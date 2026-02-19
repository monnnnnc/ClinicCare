<template>
  <div class="login-container">
    <div class="login-card card">
      <h1 class="login-title">🏥 ClinicCare Mini EMR</h1>
      <h2 class="login-subtitle">Doctor Login</h2>
      
      <div v-if="error" class="error-message">
        {{ error }}
      </div>
      
      <form @submit.prevent="handleLogin" class="login-form">
        <div class="form-group">
          <label for="email">Email</label>
          <input
            id="email"
            v-model="email"
            type="email"
            required
            placeholder="doctor@clinic.com"
            autocomplete="username"
          />
        </div>
        
        <div class="form-group">
          <label for="password">Password</label>
          <input
            id="password"
            v-model="password"
            type="password"
            required
            placeholder="Enter your password"
            autocomplete="current-password"
          />
        </div>
        
        <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
          {{ loading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
      
      <div class="login-help">
        <p>Default credentials:</p>
        <p><strong>Email:</strong> doctor@clinic.com</p>
        <p><strong>Password:</strong> password123</p>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api.js'

export default {
  name: 'LoginView',
  setup() {
    const router = useRouter()
    const email = ref('')
    const password = ref('')
    const error = ref('')
    const loading = ref(false)
    
    const handleLogin = async () => {
      error.value = ''
      loading.value = true
      
      try {
        const response = await api.login(email.value, password.value)
        localStorage.setItem('token', response.access_token)
        router.push('/')
      } catch (err) {
        error.value = err.response?.data?.detail || 'Login failed. Please try again.'
      } finally {
        loading.value = false
      }
    }
    
    return {
      email,
      password,
      error,
      loading,
      handleLogin
    }
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.login-card {
  width: 100%;
  max-width: 400px;
  margin: 2rem;
}

.login-title {
  font-size: 2rem;
  text-align: center;
  margin-bottom: 0.5rem;
  color: #2c3e50;
}

.login-subtitle {
  font-size: 1.25rem;
  text-align: center;
  margin-bottom: 2rem;
  color: #7f8c8d;
  font-weight: 400;
}

.login-form {
  margin-bottom: 2rem;
}

.btn-block {
  width: 100%;
  margin-top: 0.5rem;
}

.login-help {
  text-align: center;
  padding-top: 1.5rem;
  border-top: 1px solid #ecf0f1;
  font-size: 0.9rem;
  color: #7f8c8d;
}

.login-help p {
  margin: 0.25rem 0;
}
</style>

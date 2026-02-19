<template>
  <div>
    <div class="header">
      <h1>📝 New Consultation</h1>
      <router-link to="/" class="btn btn-secondary">
        ← Back to List
      </router-link>
    </div>
    
    <div class="card">
      <div v-if="successMessage" class="success-message">
        {{ successMessage }}
      </div>
      
      <div v-if="error" class="error-message">
        {{ error }}
      </div>
      
      <form @submit.prevent="handleSubmit">
        <div class="form-row">
          <div class="form-group">
            <label for="patientName">Patient Name *</label>
            <input
              id="patientName"
              v-model="formData.patientName"
              type="text"
              required
              placeholder="Enter patient's full name"
            />
          </div>
          
          <div class="form-group">
            <label for="patientId">Patient ID *</label>
            <input
              id="patientId"
              v-model="formData.patientId"
              type="text"
              required
              placeholder="Enter patient ID"
            />
          </div>
        </div>
        
        <div class="form-group">
          <label for="consultationDate">Consultation Date *</label>
          <input
            id="consultationDate"
            v-model="formData.consultationDate"
            type="datetime-local"
            required
          />
        </div>
        
        <div class="form-group">
          <label for="diagnosisSearch">Search Diagnosis Codes *</label>
          <input
            id="diagnosisSearch"
            v-model="searchQuery"
            type="text"
            placeholder="Search by code or description (e.g., 'diabetes', 'E11')"
            @input="searchDiagnosis"
          />
        </div>
        
        <div v-if="searchResults.length > 0" class="search-results">
          <div class="results-header">
            <strong>Search Results:</strong>
            <span class="results-count">{{ searchResults.length }} codes found</span>
          </div>
          <div class="diagnosis-list">
            <div
              v-for="code in searchResults"
              :key="code.id"
              class="diagnosis-item"
              :class="{ selected: isSelected(code.id) }"
              @click="toggleDiagnosisCode(code)"
            >
              <div class="diagnosis-code">{{ code.code }}</div>
              <div class="diagnosis-description">{{ code.description }}</div>
            </div>
          </div>
        </div>
        
        <div v-if="selectedCodes.length > 0" class="selected-codes">
          <label>Selected Diagnosis Codes:</label>
          <div class="selected-codes-list">
            <span
              v-for="code in selectedCodes"
              :key="code.id"
              class="selected-code-badge"
            >
              {{ code.code }} - {{ code.description }}
              <button
                type="button"
                class="remove-code-btn"
                @click="removeCode(code.id)"
              >
                ×
              </button>
            </span>
          </div>
        </div>
        
        <div class="form-group">
          <label for="notes">Consultation Notes *</label>
          <textarea
            id="notes"
            v-model="formData.notes"
            required
            rows="6"
            placeholder="Enter consultation notes, treatment plan, prescriptions, etc."
          ></textarea>
        </div>
        
        <div class="form-actions">
          <button
            type="submit"
            class="btn btn-primary"
            :disabled="loading || selectedCodes.length === 0"
          >
            {{ loading ? 'Saving...' : 'Save Consultation' }}
          </button>
          <router-link to="/" class="btn btn-secondary">
            Cancel
          </router-link>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api.js'

export default {
  name: 'NewConsultationView',
  setup() {
    const router = useRouter()
    const formData = ref({
      patientName: '',
      patientId: '',
      consultationDate: '',
      notes: ''
    })
    const searchQuery = ref('')
    const searchResults = ref([])
    const selectedCodes = ref([])
    const loading = ref(false)
    const error = ref('')
    const successMessage = ref('')
    
    let searchTimeout = null
    
    const searchDiagnosis = async () => {
      clearTimeout(searchTimeout)
      
      if (!searchQuery.value) {
        searchResults.value = []
        return
      }
      
      searchTimeout = setTimeout(async () => {
        try {
          searchResults.value = await api.searchDiagnosis(searchQuery.value)
        } catch (err) {
          console.error('Search error:', err)
        }
      }, 300)
    }
    
    const isSelected = (codeId) => {
      return selectedCodes.value.some(code => code.id === codeId)
    }
    
    const toggleDiagnosisCode = (code) => {
      const index = selectedCodes.value.findIndex(c => c.id === code.id)
      if (index > -1) {
        selectedCodes.value.splice(index, 1)
      } else {
        selectedCodes.value.push(code)
      }
    }
    
    const removeCode = (codeId) => {
      selectedCodes.value = selectedCodes.value.filter(code => code.id !== codeId)
    }
    
    const handleSubmit = async () => {
      error.value = ''
      successMessage.value = ''
      
      if (selectedCodes.value.length === 0) {
        error.value = 'Please select at least one diagnosis code'
        return
      }
      
      loading.value = true
      
      try {
        const consultationData = {
          patient_name: formData.value.patientName,
          patient_id: formData.value.patientId,
          consultation_date: formData.value.consultationDate,
          notes: formData.value.notes,
          diagnosis_code_ids: selectedCodes.value.map(code => code.id)
        }
        
        await api.createConsultation(consultationData)
        successMessage.value = 'Consultation saved successfully!'
        
        // Reset form
        setTimeout(() => {
          router.push('/')
        }, 1500)
      } catch (err) {
        error.value = err.response?.data?.detail || 'Failed to save consultation'
      } finally {
        loading.value = false
      }
    }
    
    onMounted(() => {
      // Set default consultation date to now
      const now = new Date()
      const offset = now.getTimezoneOffset() * 60000
      const localTime = new Date(now - offset).toISOString().slice(0, 16)
      formData.value.consultationDate = localTime
      
      // Load initial diagnosis codes
      searchDiagnosis()
    })
    
    return {
      formData,
      searchQuery,
      searchResults,
      selectedCodes,
      loading,
      error,
      successMessage,
      searchDiagnosis,
      isSelected,
      toggleDiagnosisCode,
      removeCode,
      handleSubmit
    }
  }
}
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.header h1 {
  color: #2c3e50;
  font-size: 2rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
}

.search-results {
  margin-bottom: 1.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  max-height: 300px;
  overflow-y: auto;
}

.results-header {
  display: flex;
  justify-content: space-between;
  padding: 0.75rem 1rem;
  background-color: #f8f9fa;
  border-bottom: 1px solid #ddd;
  position: sticky;
  top: 0;
}

.results-count {
  color: #7f8c8d;
  font-size: 0.9rem;
}

.diagnosis-list {
  padding: 0.5rem;
}

.diagnosis-item {
  padding: 0.75rem;
  margin-bottom: 0.5rem;
  border: 2px solid #ecf0f1;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.diagnosis-item:hover {
  border-color: #3498db;
  background-color: #f8f9fa;
}

.diagnosis-item.selected {
  border-color: #3498db;
  background-color: #ebf5fb;
}

.diagnosis-code {
  font-weight: 600;
  color: #2c3e50;
  margin-bottom: 0.25rem;
}

.diagnosis-description {
  font-size: 0.9rem;
  color: #7f8c8d;
}

.selected-codes {
  margin-bottom: 1.5rem;
}

.selected-codes label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: #2c3e50;
}

.selected-codes-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.selected-code-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0.75rem;
  background-color: #3498db;
  color: white;
  border-radius: 4px;
  font-size: 0.9rem;
}

.remove-code-btn {
  background: none;
  border: none;
  color: white;
  font-size: 1.5rem;
  line-height: 1;
  cursor: pointer;
  padding: 0;
  margin: 0;
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.remove-code-btn:hover {
  opacity: 0.8;
}

.form-actions {
  display: flex;
  gap: 1rem;
  margin-top: 2rem;
}

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>

<template>
  <div>
    <div class="header">
      <h1>📋 Consultation Records</h1>
      <router-link to="/new-consultation" class="btn btn-primary">
        + New Consultation
      </router-link>
    </div>
    
    <div class="card">
      <div v-if="error" class="error-message">
        {{ error }}
      </div>
      
      <div v-if="loading" class="loading">
        Loading consultations...
      </div>
      
      <div v-else-if="consultations.length === 0" class="empty-state">
        <p>No consultation records found.</p>
        <router-link to="/new-consultation" class="btn btn-primary">
          Create First Consultation
        </router-link>
      </div>
      
      <div v-else class="table-container">
        <table>
          <thead>
            <tr>
              <th>Date</th>
              <th>Patient Name</th>
              <th>Patient ID</th>
              <th>Diagnosis Codes</th>
              <th>Doctor</th>
              <th>Notes</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="consultation in consultations" :key="consultation.id">
              <td>{{ formatDate(consultation.consultation_date) }}</td>
              <td>{{ consultation.patient_name }}</td>
              <td>{{ consultation.patient_id }}</td>
              <td>
                <div class="diagnosis-codes">
                  <span 
                    v-for="code in consultation.diagnosis_codes" 
                    :key="code.id"
                    class="code-badge"
                    :title="code.description"
                  >
                    {{ code.code }}
                  </span>
                </div>
              </td>
              <td>{{ consultation.doctor_name }}</td>
              <td class="notes-cell">
                <div class="notes-preview">{{ consultation.notes }}</div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import api from '../services/api.js'

export default {
  name: 'ConsultationListView',
  setup() {
    const consultations = ref([])
    const loading = ref(true)
    const error = ref('')
    
    const loadConsultations = async () => {
      loading.value = true
      error.value = ''
      
      try {
        consultations.value = await api.getConsultations()
      } catch (err) {
        error.value = err.response?.data?.detail || 'Failed to load consultations'
      } finally {
        loading.value = false
      }
    }
    
    const formatDate = (dateString) => {
      const date = new Date(dateString)
      return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }
    
    onMounted(() => {
      loadConsultations()
    })
    
    return {
      consultations,
      loading,
      error,
      formatDate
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

.empty-state {
  text-align: center;
  padding: 3rem;
  color: #7f8c8d;
}

.empty-state p {
  font-size: 1.2rem;
  margin-bottom: 1.5rem;
}

.table-container {
  overflow-x: auto;
}

.diagnosis-codes {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.code-badge {
  display: inline-block;
  padding: 0.25rem 0.5rem;
  background-color: #3498db;
  color: white;
  border-radius: 4px;
  font-size: 0.85rem;
  font-weight: 500;
  cursor: help;
}

.notes-cell {
  max-width: 300px;
}

.notes-preview {
  max-height: 60px;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}
</style>

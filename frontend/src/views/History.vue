
<script setup>
import { ref, onMounted } from 'vue'
import { History, RefreshCw } from '@lucide/vue'
import api from '../services/api'

const analyses = ref([])
const loading = ref(false)
const errorMessage = ref('')

async function loadHistory() {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('linear/history/')
    analyses.value = response.data.history
  } catch (error) {
    console.error('History loading error:', error)
    errorMessage.value = 'Unable to load analysis history.'
  } finally {
    loading.value = false
  }
}

function formatDate(date) {
  return new Date(date).toLocaleString()
}

function formatType(type) {
  const types = {
    linear: 'Pricing Prediction',
    lstm: 'Sales Forecast',
    sentiment: 'Sentiment Analysis'
  }
  return types[type] || type
}

onMounted(loadHistory)
</script>

<template>
  <div class="prediction-page">
    <div class="page-heading">
      <div>
        <p class="welcome-label">YOUR ACTIVITY</p>
        <h1>Analysis History</h1>
        <p>Review your previous AI predictions and analyses.</p>
      </div>

      <div class="page-icon">
        <History :size="25" />
      </div>
    </div>

    <section class="history-card">
      <div class="history-header">
        <div>
          <h2>Previous Analyses</h2>
          <p>{{ analyses.length }} analysis(es) recorded</p>
        </div>

        <button
          class="refresh-button"
          @click="loadHistory"
          :disabled="loading"
        >
          <RefreshCw :size="16" />
          Refresh
        </button>
      </div>

      <p v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </p>

      <div v-if="loading" class="history-empty">
        Loading history...
      </div>

      <div v-else-if="analyses.length === 0" class="history-empty">
        <History :size="35" />
        <h3>No analyses yet</h3>
        <p>Your saved AI analyses will appear here.</p>
      </div>

      <div v-else class="history-table-wrapper">
        <table class="history-table">
          <thead>
            <tr>
              <th>Type</th>
              <th>Input</th>
              <th>Result</th>
              <th>Date</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="item in analyses" :key="item.id">
              <td>
                <span class="history-type">
                  {{ formatType(item.analysis_type) }}
                </span>
              </td>

              <td>
                <pre>{{ JSON.stringify(item.input_data, null, 2) }}</pre>
              </td>

              <td>
                <pre>{{ JSON.stringify(item.result_data, null, 2) }}</pre>
              </td>

              <td>{{ formatDate(item.created_at) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>


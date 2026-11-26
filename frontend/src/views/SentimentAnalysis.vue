
<script setup>
import { ref } from 'vue'
import { MessageSquareText, LoaderCircle } from '@lucide/vue'
import api from '../services/api'

import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
  Title,
} from 'chart.js'

import { Doughnut } from 'vue-chartjs'

// Register Chart.js components
ChartJS.register(
  ArcElement,
  Tooltip,
  Legend,
  Title
)

// Form and result data
const review = ref('')
const result = ref(null)
const errorMessage = ref('')
const loading = ref(false)
const chartData = ref(null)

// Chart options
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'bottom',
    },
    title: {
      display: true,
      text: 'Detected Customer Sentiment',
    },
    tooltip: {
      callbacks: {
        label(context) {
          return `${context.label}: ${context.raw.toFixed(2)}%`
        },
      },
    },
  },
}

// Analyze sentiment
async function analyzeSentiment() {
  result.value = null
  chartData.value = null
  errorMessage.value = ''

  if (!review.value.trim()) {
    errorMessage.value = 'Please enter a customer review.'
    return
  }

  loading.value = true

  try {
    // 1. Call sentiment API
    const response = await api.post('sentiment/analyze/', {
      text: review.value,
    })

    result.value = response.data

    // 2. Prepare sentiment chart
    const sentiment = String(response.data.sentiment).toUpperCase()
    const confidence = Number(response.data.confidence) * 100

    const labels = ['POSITIVE', 'NEUTRAL', 'NEGATIVE']

    chartData.value = {
      labels,
      datasets: [
        {
          data: labels.map(label =>
            label === sentiment ? confidence : 0
          ),
          backgroundColor: [
            '#16a34a',
            '#eab308',
            '#ef4444',
          ],
          borderWidth: 0,
        },
      ],
    }

    // 3. Save analysis in History
    try {
      await api.post('linear/history/save/', {
        analysis_type: 'sentiment',
        input_data: {
          text: review.value,
        },
        result_data: response.data,
      })

      console.log('Sentiment analysis saved successfully.')
    } catch (historyError) {
      console.error(
        'Unable to save sentiment history:',
        historyError
      )
    }

  } catch (error) {
    console.error('Sentiment API error:', error)

    errorMessage.value =
      error.response?.data?.error ||
      error.response?.data?.detail ||
      'Unable to connect to the sentiment analysis service.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="prediction-page">

    <!-- Page heading -->
    <div class="page-header">
      <div class="page-heading">
        <div class="page-icon purple-page-icon">
          <MessageSquareText :size="24" />
        </div>

        <div>
          <h1>Sentiment Analysis</h1>
          <p>
            Analyze customer reviews using artificial intelligence.
          </p>
        </div>
      </div>
    </div>

    <div class="prediction-card">

      <!-- Input -->
      <div class="card-heading">
        <h2>Customer Review</h2>
        <span class="model-label purple-label">
          DistilBERT Model
        </span>
      </div>

      <label class="review-label">
        Enter a customer review
      </label>

      <textarea
        v-model="review"
        rows="6"
        placeholder="Example: This product is excellent! I love the quality."
      ></textarea>

      <p v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </p>

      <button
        class="analyze-button"
        @click="analyzeSentiment"
        :disabled="loading"
      >
        <LoaderCircle
          v-if="loading"
          :size="18"
          class="loading-icon"
        />

        {{ loading ? 'Analyzing...' : 'Analyze Sentiment' }}
      </button>

      <!-- Analysis result -->
      <div v-if="result" class="result-box">
        <h3>Analysis Result</h3>

        <p>
          Sentiment:
          <strong>{{ result.sentiment }}</strong>
        </p>

        <p>
          Confidence:
          <strong>
            {{ (Number(result.confidence) * 100).toFixed(2) }}%
          </strong>
        </p>
      </div>

      <!-- Sentiment chart -->
      <div v-if="chartData" class="chart-card">
        <Doughnut
          :data="chartData"
          :options="chartOptions"
        />
      </div>

    </div>
  </div>
</template>

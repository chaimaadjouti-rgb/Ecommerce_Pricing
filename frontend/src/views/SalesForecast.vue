
<script setup>
import { ref } from 'vue'
import { TrendingUp, CalendarDays, LoaderCircle } from '@lucide/vue'
import api from '../services/api'

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

import { Line } from 'vue-chartjs'

// Register Chart.js components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
)

// Chart data
const chartData = ref(null)

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'top',
    },
    title: {
      display: true,
      text: 'Sales Forecast',
    },
  },
  scales: {
    y: {
      beginAtZero: true,
      title: {
        display: true,
        text: 'Quantity sold',
      },
    },
  },
}

// Form data
const quantities = ref(['', '', '', '', '', '', ''])
const prediction = ref(null)
const errorMessage = ref('')
const loading = ref(false)

// Forecast function
async function forecastSales() {
  prediction.value = null
  chartData.value = null
  errorMessage.value = ''

  const values = quantities.value.map(Number)

  // Validate inputs
  if (
    quantities.value.some(value => value === '') ||
    values.some(value => !Number.isFinite(value) || value < 0)
  ) {
    errorMessage.value =
      'Please enter seven valid non-negative quantities.'
    return
  }

  loading.value = true

  try {
    // Call LSTM API
    const response = await api.post('lstm/forecast/', {
      quantities: values,
    })

    prediction.value = response.data

    // Prepare chart data
    const predicted = Number(
      response.data.predicted_next_day_quantity
    )

    chartData.value = {
      labels: [
        'Day 1',
        'Day 2',
        'Day 3',
        'Day 4',
        'Day 5',
        'Day 6',
        'Day 7',
        'Next Day',
      ],
      datasets: [
        {
          label: 'Historical Sales',
          data: [...values, null],
          borderColor: '#3b82f6',
          backgroundColor: '#3b82f6',
          tension: 0.3,
        },
        {
          label: 'Predicted Sales',
          data: [
            null,
            null,
            null,
            null,
            null,
            null,
            values[6],
            predicted,
          ],
          borderColor: '#16a34a',
          backgroundColor: '#16a34a',
          tension: 0.3,
        },
      ],
    }

    // Save forecast in History
    try {
      await api.post('linear/history/save/', {
        analysis_type: 'lstm',
        input_data: {
          quantities: values,
        },
        result_data: response.data,
      })

      console.log('Forecast saved successfully.')
    } catch (historyError) {
      console.error(
        'Unable to save forecast history:',
        historyError
      )
    }

  } catch (error) {
    errorMessage.value =
      error.response?.data?.error ||
      error.response?.data?.detail ||
      'Unable to connect to the forecasting service.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="prediction-page">

    <!-- Page heading -->
    <div class="page-heading">
      <div>
        <p class="welcome-label">AI POWERED SERVICE</p>
        <h1>Sales Forecast</h1>
        <p>Predict the next day's sales using the LSTM model.</p>
      </div>

      <div class="page-icon green-page-icon">
        <TrendingUp :size="25" />
      </div>
    </div>

    <div class="prediction-layout">

      <!-- Input form -->
      <section class="prediction-form-card">
        <div class="card-heading green-heading">
          <CalendarDays :size="22" />
          <div>
            <h2>Last 7 Days Sales</h2>
            <p>
              Enter the quantities sold during the last seven days.
            </p>
          </div>
        </div>

        <form @submit.prevent="forecastSales">

          <div
            v-for="(quantity, index) in quantities"
            :key="index"
            class="quantity-field"
          >
            <label :for="'day-' + index">
              Day {{ index + 1 }}
            </label>

            <input
              :id="'day-' + index"
              v-model="quantities[index]"
              type="number"
              min="0"
              step="any"
              placeholder="Enter quantity"
              required
            />
          </div>

          <p class="input-help">
            Enter seven consecutive daily sales quantities,
            from oldest to most recent.
          </p>

          <button
            type="submit"
            :disabled="loading"
            class="forecast-button"
          >
            <LoaderCircle
              v-if="loading"
              :size="18"
              class="loading-icon"
            />
            {{ loading ? 'Forecasting...' : 'Forecast Sales' }}
          </button>
        </form>

        <p v-if="errorMessage" class="error-message">
          {{ errorMessage }}
        </p>
      </section>

      <!-- Forecast result and chart -->
      <section class="prediction-result-card">

        <div class="result-title">
          <h2>Forecast Result</h2>
          <span class="lstm-label">LSTM Model</span>
        </div>

        <!-- Prediction result -->
        <div v-if="prediction" class="result-content">
          <p class="result-label">
            Predicted Next Day Quantity
          </p>

          <h1 class="forecast-number">
            {{
              Number(
                prediction.predicted_next_day_quantity
              ).toFixed(2)
            }}
          </h1>

          <p class="result-description">
            Estimated sales quantity for the next day
            based on the last seven days.
          </p>
        </div>

        <!-- Chart -->
        <div v-if="chartData" class="chart-card">
          <Line
            :data="chartData"
            :options="chartOptions"
          />
        </div>

        <!-- Empty state -->
        <div v-if="!prediction" class="empty-result">
          <div class="empty-icon green-empty-icon">
            <TrendingUp :size="30" />
          </div>

          <h3>No forecast yet</h3>

          <p>
            Enter seven daily quantities to predict
            the next day's sales.
          </p>
        </div>

      </section>
    </div>
  </div>
</template>


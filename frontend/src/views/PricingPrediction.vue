
<script setup>
import { ref } from 'vue'
import { Tags, TrendingUp, LoaderCircle } from '@lucide/vue'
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

// Form and prediction data
const unitPrice = ref('')
const prediction = ref(null)
const errorMessage = ref('')
const loading = ref(false)
const chartData = ref(null)

// Chart options
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'top',
    },
    title: {
      display: true,
      text: 'Price vs Predicted Quantity',
    },
  },
  scales: {
    x: {
      title: {
        display: true,
        text: 'Product Price ($)',
      },
    },
    y: {
      beginAtZero: true,
      title: {
        display: true,
        text: 'Predicted Quantity',
      },
    },
  },
}

// Prediction function
async function predictQuantity() {
  prediction.value = null
  chartData.value = null
  errorMessage.value = ''

  const price = Number(unitPrice.value)

  if (
    unitPrice.value === '' ||
    !Number.isFinite(price) ||
    price <= 0
  ) {
    errorMessage.value = 'Please enter a valid positive price.'
    return
  }

  loading.value = true

  try {
    // 1. Get the main prediction
    const response = await api.post('linear/predict/', {
      UnitPrice: price,
    })

    prediction.value = response.data

    // 2. Generate nearby prices for the chart
    const prices = [
      Math.max(0.01, price - 2),
      Math.max(0.01, price - 1),
      price,
      price + 1,
      price + 2,
    ]

    // 3. Get predictions for each price
    const chartResponses = await Promise.all(
      prices.map(p =>
        api.post('linear/predict/', {
          UnitPrice: p,
        })
      )
    )

    // 4. Prepare chart data
    chartData.value = {
      labels: prices.map(p => p.toFixed(2)),
      datasets: [
        {
          label: 'Predicted Quantity',
          data: chartResponses.map(item =>
            Number(item.data.predicted_quantity)
          ),
          borderColor: '#3b82f6',
          backgroundColor: '#3b82f6',
          pointRadius: 5,
          tension: 0.3,
          fill: false,
        },
      ],
    }

    // 5. Save the main analysis in History
    try {
      await api.post('linear/history/save/', {
        analysis_type: 'linear',
        input_data: {
          UnitPrice: price,
        },
        result_data: response.data,
      })

      console.log('Analysis saved successfully.')
    } catch (historyError) {
      console.error('History saving error:', historyError)
    }

  } catch (error) {
    console.error('Prediction API error:', error)

    errorMessage.value =
      error.response?.data?.error ||
      error.response?.data?.detail ||
      'Unable to connect to the prediction service.'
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
        <h1>Pricing Prediction</h1>
        <p>
          Estimate product sales quantity based on its unit price.
        </p>
      </div>

      <div class="page-icon">
        <Tags :size="25" />
      </div>
    </div>

    <div class="prediction-layout">

      <!-- Input form -->
      <section class="prediction-form-card">
        <div class="card-heading">
          <TrendingUp :size="22" />
          <div>
            <h2>Predict Product Quantity</h2>
            <p>Enter the product price to get a prediction.</p>
          </div>
        </div>

        <form @submit.prevent="predictQuantity">
          <label for="unitPrice">Product Unit Price</label>

          <div class="price-input">
            <span>$</span>

            <input
              id="unitPrice"
              v-model="unitPrice"
              type="number"
              min="0.01"
              step="any"
              placeholder="Enter unit price"
              required
            />
          </div>

          <p class="input-help">
            Enter the price of one product.
          </p>

          <button type="submit" :disabled="loading">
            <LoaderCircle
              v-if="loading"
              :size="18"
              class="loading-icon"
            />

            {{ loading ? 'Predicting...' : 'Predict Quantity' }}
          </button>
        </form>

        <p v-if="errorMessage" class="error-message">
          {{ errorMessage }}
        </p>
      </section>

      <!-- Prediction result and chart -->
      <section class="prediction-result-card">

        <div class="result-title">
          <h2>Prediction Result</h2>
          <span>Linear Regression</span>
        </div>

        <!-- Main prediction -->
        <div v-if="prediction" class="result-content">
          <p class="result-label">Estimated Quantity</p>

          <h1>
            {{ Number(prediction.predicted_quantity).toFixed(2) }}
          </h1>

          <p class="result-description">
            Estimated quantity for a unit price of
            {{ prediction.UnitPrice }}.
          </p>
        </div>

        <!-- Price and quantity chart -->
        <div v-if="chartData" class="chart-card">
          <Line
            :data="chartData"
            :options="chartOptions"
          />
        </div>

        <!-- Empty state -->
        <div v-if="!prediction" class="empty-result">
          <div class="empty-icon">
            <TrendingUp :size="30" />
          </div>

          <h3>No prediction yet</h3>

          <p>
            Enter a price and click Predict Quantity
            to see the result.
          </p>
        </div>

      </section>
    </div>
  </div>
</template>


<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import {
  Tags,
  TrendingUp,
  MessageSquareText,
  ArrowRight,
  BrainCircuit,
  RefreshCw,
} from '@lucide/vue'
import api from '../services/api'

const models = [
  {
    title: 'Pricing Prediction',
    description: 'Estimate the quantity of products sold according to their price.',
    detail: 'Linear Regression',
    path: '/pricing',
    icon: Tags,
    color: 'blue',
  },
  {
    title: 'Sales Forecast',
    description: 'Predict the next day sales using the previous seven days.',
    detail: 'LSTM Neural Network',
    path: '/sales-forecast',
    icon: TrendingUp,
    color: 'green',
  },
  {
    title: 'Sentiment Analysis',
    description: 'Analyze customer reviews and identify their sentiment.',
    detail: 'DistilBERT',
    path: '/sentiment',
    icon: MessageSquareText,
    color: 'purple',
  },
]

const statistics = ref({
  total: 0,
  linear: 0,
  lstm: 0,
  sentiment: 0,
})

const loading = ref(true)
const errorMessage = ref('')

const loadStatistics = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('linear/history/')
    const history = response.data.history || []

    statistics.value = {
      total: history.length,
      linear: history.filter(item => item.analysis_type === 'linear').length,
      lstm: history.filter(item => item.analysis_type === 'lstm').length,
      sentiment: history.filter(item => item.analysis_type === 'sentiment').length,
    }
  } catch (error) {
    errorMessage.value = 'Unable to load statistics. Please check the backend server.'
    console.error('Dashboard statistics error:', error)
  } finally {
    loading.value = false
  }
}

onMounted(loadStatistics)
</script>

<template>
  <div class="dashboard">
    <header class="dashboard-header">
      <div>
        <p class="welcome-label">OVERVIEW</p>
        <h1>Dashboard</h1>
        <p class="dashboard-subtitle">
          Welcome to Ecommerce Pricing AI. Manage your business with intelligent predictions.
        </p>
      </div>

      <div class="header-icon">
        <BrainCircuit :size="25" />
      </div>
    </header>

    <section class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon blue-bg">
          <BrainCircuit :size="22" />
        </div>
        <div>
          <p>Total Analyses</p>
          <h2>{{ loading ? '...' : statistics.total }}</h2>
          <span>All AI services combined</span>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon green-bg">
          <TrendingUp :size="22" />
        </div>
        <div>
          <p>Sales Forecasts</p>
          <h2>{{ loading ? '...' : statistics.lstm }}</h2>
          <span>LSTM analyses performed</span>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon purple-bg">
          <Tags :size="22" />
        </div>
        <div>
          <p>Pricing Predictions</p>
          <h2>{{ loading ? '...' : statistics.linear }}</h2>
          <span>Linear Regression analyses</span>
        </div>
      </div>
    </section>

    <section class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon purple-bg">
          <MessageSquareText :size="22" />
        </div>
        <div>
          <p>Reviews Analyzed</p>
          <h2>{{ loading ? '...' : statistics.sentiment }}</h2>
          <span>DistilBERT analyses performed</span>
        </div>
      </div>
    </section>

    <p v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </p>

    <div class="dashboard-refresh">
      <button class="refresh-button" @click="loadStatistics" :disabled="loading">
        <RefreshCw :size="16" />
        {{ loading ? 'Loading...' : 'Refresh statistics' }}
      </button>
    </div>

    <section class="models-section">
      <div class="section-heading">
        <div>
          <h2>AI Models & Services</h2>
          <p>Choose a service to start your analysis.</p>
        </div>
      </div>

      <div class="models-grid">
        <article
          v-for="model in models"
          :key="model.path"
          class="model-card"
        >
          <div class="model-card-top">
            <div :class="['model-icon', model.color]">
              <component :is="model.icon" :size="24" />
            </div>
            <span class="model-status">Available</span>
          </div>

          <h3>{{ model.title }}</h3>
          <p class="model-description">{{ model.description }}</p>

          <span class="model-detail">{{ model.detail }}</span>

          <RouterLink :to="model.path" class="model-link">
            Open service
            <ArrowRight :size="17" />
          </RouterLink>
        </article>
      </div>
    </section>
  </div>
</template>

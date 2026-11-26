
import { createRouter, createWebHistory } from 'vue-router'

import Dashboard from '../views/Dashboard.vue'
import PricingPrediction from '../views/PricingPrediction.vue'
import SalesForecast from '../views/SalesForecast.vue'
import SentimentAnalysis from '../views/SentimentAnalysis.vue'
import History from '../views/History.vue'

const routes = [
  { path: '/', name: 'Dashboard', component: Dashboard },
  { path: '/pricing', name: 'PricingPrediction', component: PricingPrediction },
  { path: '/sales-forecast', name: 'SalesForecast', component: SalesForecast },
  { path: '/sentiment', name: 'SentimentAnalysis', component: SentimentAnalysis },
  { path: '/history', name: 'History', component: History },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router

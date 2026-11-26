
<script setup>
import {
  LayoutDashboard,
  Tags,
  TrendingUp,
  MessageSquareText,
  History,
} from '@lucide/vue'

const menuItems = [
  { name: 'Dashboard', path: '/', icon: LayoutDashboard },
  { name: 'Pricing Prediction', path: '/pricing', icon: Tags },
  { name: 'Sales Forecast', path: '/sales-forecast', icon: TrendingUp },
  { name: 'Sentiment Analysis', path: '/sentiment', icon: MessageSquareText },
  { name: 'History', path: '/history', icon: History },
]
</script>

<template>
  <aside class="sidebar">
    <div class="sidebar-brand">
      <div class="brand-icon">EP</div>
      <div>
        <h2>Ecommerce</h2>
        <span>Pricing AI</span>
      </div>
    </div>

    <div class="sidebar-section">
      <p class="menu-label">MAIN MENU</p>

      <nav class="sidebar-nav">
        <RouterLink
          v-for="item in menuItems"
          :key="item.path"
          :to="item.path"
          class="nav-link"
          active-class="active"
          exact-active-class="active"
        >
          <component :is="item.icon" :size="20" />
          <span>{{ item.name }}</span>
        </RouterLink>
      </nav>
    </div>

    <div class="sidebar-footer">
      <p>AI-Powered E-commerce</p>
      <span>Smart Business Decisions</span>
    </div>
  </aside>
</template>

<template>
  <div class="app">
    <!-- Left vertical navigation rail (fixed). Collapses to an icons-only rail. -->
    <aside class="sidebar" :class="{ collapsed }">
      <div class="brand">
        <!-- Brand lockup: compact mark (always visible) + text (hidden when collapsed) -->
        <div class="brand-lockup">
          <span class="brand-mark" aria-hidden="true">C</span>
          <div class="brand-text">
            <h1>{{ t('nav.companyName') }}</h1>
            <span class="subtitle">{{ t('nav.subtitle') }}</span>
          </div>
        </div>
        <!-- Manual collapse/expand toggle. Chevron rotates 180deg when collapsed. -->
        <button
          class="sidebar-toggle"
          type="button"
          :title="collapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          :aria-label="collapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          @click="toggleSidebar"
        >
          <svg class="toggle-icon" width="18" height="18" viewBox="0 0 20 20" fill="none">
            <path d="M12.5 5L7.5 10l5 5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </button>
      </div>

      <nav class="nav-list">
        <router-link to="/" class="nav-item" :class="{ active: $route.path === '/' }" :title="t('nav.overview')">
          <!-- overview: grid/dashboard -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <rect x="2.5" y="2.5" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <rect x="11.5" y="2.5" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <rect x="2.5" y="11.5" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <rect x="11.5" y="11.5" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.5"/>
          </svg>
          <span>{{ t('nav.overview') }}</span>
        </router-link>

        <router-link to="/inventory" class="nav-item" :class="{ active: $route.path === '/inventory' }" :title="t('nav.inventory')">
          <!-- inventory: stacked boxes -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path d="M10 2.5L17 6v8l-7 3.5L3 14V6l7-3.5z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M3 6l7 3.5L17 6M10 9.5V17.5" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
          </svg>
          <span>{{ t('nav.inventory') }}</span>
        </router-link>

        <router-link to="/orders" class="nav-item" :class="{ active: $route.path === '/orders' }" :title="t('nav.orders')">
          <!-- orders: clipboard -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <rect x="4" y="3.5" width="12" height="14" rx="1.5" stroke="currentColor" stroke-width="1.5"/>
            <path d="M7.5 3.5V2.5h5v1M7.5 8.5h5M7.5 12h5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
          <span>{{ t('nav.orders') }}</span>
        </router-link>

        <router-link to="/spending" class="nav-item" :class="{ active: $route.path === '/spending' }" :title="t('nav.finance')">
          <!-- finance: coins -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <ellipse cx="10" cy="5.5" rx="6" ry="2.5" stroke="currentColor" stroke-width="1.5"/>
            <path d="M4 5.5v9c0 1.38 2.69 2.5 6 2.5s6-1.12 6-2.5v-9M4 10c0 1.38 2.69 2.5 6 2.5s6-1.12 6-2.5" stroke="currentColor" stroke-width="1.5"/>
          </svg>
          <span>{{ t('nav.finance') }}</span>
        </router-link>

        <router-link to="/demand" class="nav-item" :class="{ active: $route.path === '/demand' }" :title="t('nav.demandForecast')">
          <!-- demand: line chart -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path d="M3 3v14h14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M6 12l3-3 2.5 2.5L16.5 6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span>{{ t('nav.demandForecast') }}</span>
        </router-link>

        <router-link to="/reports" class="nav-item" :class="{ active: $route.path === '/reports' }" :title="t('nav.reports')">
          <!-- reports: document -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path d="M5 2.5h6l4 4v11H5v-15z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M11 2.5v4h4M7.5 10.5h5M7.5 13.5h5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span>{{ t('nav.reports') }}</span>
        </router-link>

        <router-link to="/restocking" class="nav-item" :class="{ active: $route.path === '/restocking' }" :title="t('nav.restocking')">
          <!-- restocking: rotate/refresh -->
          <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path d="M16 7A7 7 0 003.5 6.5M4 3.5V7h3.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M4 13a7 7 0 0012.5.5M16 16.5V13h-3.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span>{{ t('nav.restocking') }}</span>
        </router-link>
      </nav>

      <!-- Footer pinned to bottom holds locale + profile controls (SaaS bottom-left pattern) -->
      <div class="sidebar-footer">
        <LanguageSwitcher />
        <ProfileMenu
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
      </div>
    </aside>

    <!-- Content column: sticky FilterBar + scrolling view -->
    <div class="content">
      <FilterBar />
      <main class="main-content">
        <router-view />
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed } from 'vue'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const showProfileDetails = ref(false)
    const showTasks = ref(false)
    const apiTasks = ref([])

    // ---- Collapsible sidebar (icons-only rail) ----
    // Below the breakpoint the rail is FORCED collapsed (icons-only) as the
    // responsive treatment. Above it, we honor the user's manual preference
    // persisted in localStorage ('1' = collapsed, '0'/absent = expanded).
    // A manual toggle always updates the stored preference; on viewport
    // changes we re-resolve so the two rules coexist predictably.
    const COLLAPSE_BREAKPOINT = 1024
    const STORAGE_KEY = 'sidebar-collapsed'
    const collapsed = ref(false)
    // matchMedia guarded for SSR/test environments without window.matchMedia
    const mql = typeof window !== 'undefined' && window.matchMedia
      ? window.matchMedia(`(max-width: ${COLLAPSE_BREAKPOINT}px)`)
      : null

    const resolveCollapsed = () => {
      if (mql && mql.matches) {
        // Small screen → always icons-only rail (responsive auto-collapse).
        collapsed.value = true
      } else {
        // Large screen → restore the user's stored manual choice.
        collapsed.value = localStorage.getItem(STORAGE_KEY) === '1'
      }
    }

    const toggleSidebar = () => {
      collapsed.value = !collapsed.value
      // Persist the manual choice; the responsive rule re-applies on resize.
      localStorage.setItem(STORAGE_KEY, collapsed.value ? '1' : '0')
    }

    const handleMediaChange = () => resolveCollapsed()

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some(t => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(t => t.id === taskId)
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter(t => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find(t => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status = mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex(t => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    onMounted(() => {
      loadTasks()
      // Resolve initial collapse state and react to viewport width changes.
      resolveCollapsed()
      if (mql) mql.addEventListener('change', handleMediaChange)
    })

    onUnmounted(() => {
      if (mql) mql.removeEventListener('change', handleMediaChange)
    })

    return {
      t,
      showProfileDetails,
      showTasks,
      tasks,
      addTask,
      deleteTask,
      toggleTask,
      collapsed,
      toggleSidebar
    }
  }
}
</script>

<style>
/* ============================================================
   Design tokens — "Industrial precision + amber" system.
   Graphite/slate neutrals stay quiet; the ONE bold move is the
   amber accent (brand/interactive). Semantic colors are held
   separate so they keep their data meaning (green/blue/yellow/red).
   ============================================================ */
:root {
  /* Neutrals / surfaces */
  --bg: #f6f7f9;
  --surface: #ffffff;
  --ink: #0f172a;
  --text: #334155;
  --muted: #64748b;
  --line: #e2e8f0;
  --line-soft: #f1f5f9;

  /* Accent — amber brand/interactive (distinct from warning orange-red) */
  --accent: #d97706;
  --accent-strong: #b45309;
  --accent-soft: #fef3c7;
  --accent-ring: rgba(217, 119, 6, 0.18);

  /* Semantic — DO NOT retint to amber; these carry data meaning */
  --success: #059669;
  --danger: #dc2626;
  --info: #2563eb;
  --warning: #ea580c;

  /* Spacing scale (4px base) */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-7: 28px;
  --space-8: 32px;

  /* Radius */
  --radius-sm: 6px;
  --radius: 10px;
  --radius-lg: 14px;

  /* Shadows */
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 12px rgba(0, 0, 0, 0.06);

  /* Type families */
  --font-body: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  --font-display: 'Space Grotesk', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: var(--font-body);
  background: var(--bg);
  color: var(--text);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Row layout: fixed sidebar + fluid content column */
.app {
  display: flex;
  flex-direction: row;
  min-height: 100vh;
}

/* ---- Sidebar (fixed left rail) ---- */
.sidebar {
  width: 240px;
  flex-shrink: 0;
  background: var(--surface);
  border-right: 1px solid var(--line);
  position: sticky;
  top: 0;
  height: 100vh;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
  overflow-x: hidden;
  /* Smoothly reflow content when collapsing/expanding */
  transition: width 0.2s ease;
}

.brand {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-2);
  padding: var(--space-5) var(--space-4) var(--space-4);
  border-bottom: 1px solid var(--line-soft);
}

.brand-lockup {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  min-width: 0;
}

/* Compact brand mark — the persistent logo shown in both states */
.brand-mark {
  flex-shrink: 0;
  width: 32px;
  height: 32px;
  border-radius: var(--radius-sm);
  background: var(--accent-soft);
  color: var(--accent-strong);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-display);
  font-size: 1rem;
  font-weight: 700;
}

.brand-text {
  min-width: 0;
}

/* Collapse/expand toggle button */
.sidebar-toggle {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  padding: 0;
  border: none;
  border-radius: var(--radius-sm);
  background: none;
  color: var(--muted);
  cursor: pointer;
  transition: all 0.2s ease;
}

.sidebar-toggle:hover {
  color: var(--ink);
  background: var(--line-soft);
}

.toggle-icon {
  transition: transform 0.2s ease;
}

.brand h1 {
  font-family: var(--font-display);
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--ink);
  letter-spacing: -0.02em;
}

.brand .subtitle {
  display: block;
  margin-top: var(--space-1);
  font-size: 0.75rem;
  color: var(--muted);
  font-weight: 400;
}

.nav-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  padding: var(--space-4) var(--space-3);
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) var(--space-3);
  color: var(--muted);
  text-decoration: none;
  font-weight: 500;
  font-size: 0.9rem;
  border-radius: var(--radius-sm);
  transition: all 0.2s ease;
  position: relative;
}

.nav-item .nav-icon {
  flex-shrink: 0;
  color: var(--muted);
  transition: color 0.2s ease;
}

.nav-item:hover {
  color: var(--ink);
  background: var(--line-soft);
}

/* SIGNATURE — active nav item = amber "production-line status bar" on the
   left edge + soft amber field + amber icon. The one bold element. */
.nav-item.active {
  color: var(--accent-strong);
  background: var(--accent-soft);
}

.nav-item.active .nav-icon {
  color: var(--accent);
}

.nav-item.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 3px;
  height: 60%;
  border-radius: 0 2px 2px 0;
  background: var(--accent);
}

/* Footer pinned to bottom: locale + profile */
.sidebar-footer {
  margin-top: auto;
  padding: var(--space-4) var(--space-3);
  border-top: 1px solid var(--line-soft);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

/* ---- Content column ---- */
.content {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
  width: 100%;
  max-width: 1440px;
  padding: var(--space-6) var(--space-8);
}

.page-header {
  margin-bottom: var(--space-6);
}

.page-header h2 {
  font-family: var(--font-display);
  font-size: 1.875rem;
  font-weight: 700;
  color: var(--ink);
  margin-bottom: 0.375rem;
  letter-spacing: -0.025em;
}

.page-header p {
  color: var(--muted);
  font-size: 0.938rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--space-5);
  margin-bottom: var(--space-6);
}

.stat-card {
  background: var(--surface);
  padding: var(--space-5);
  border-radius: var(--radius);
  border: 1px solid var(--line);
  transition: all 0.2s ease;
}

.stat-card:hover {
  border-color: var(--accent);
  box-shadow: var(--shadow-md);
}

.stat-label {
  color: var(--muted);
  font-size: 0.875rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 0.625rem;
}

.stat-value {
  font-family: var(--font-display);
  font-size: 2.25rem;
  font-weight: 700;
  color: var(--ink);
  letter-spacing: -0.025em;
  /* Tabular figures — "instrument readout" feel */
  font-feature-settings: 'tnum' 1;
}

/* Semantic stat colors kept literal — they carry data meaning, not brand */
.stat-card.warning .stat-value {
  color: var(--warning);
}

.stat-card.success .stat-value {
  color: var(--success);
}

.stat-card.danger .stat-value {
  color: var(--danger);
}

.stat-card.info .stat-value {
  color: var(--info);
}

.card {
  background: var(--surface);
  border-radius: var(--radius);
  padding: var(--space-5);
  border: 1px solid var(--line);
  margin-bottom: var(--space-5);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-4);
  padding-bottom: 0.875rem;
  border-bottom: 1px solid var(--line);
}

.card-title {
  font-family: var(--font-display);
  font-size: 1.125rem;
  font-weight: 700;
  color: var(--ink);
  letter-spacing: -0.025em;
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: var(--bg);
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

th {
  text-align: left;
  padding: 0.5rem 0.75rem;
  font-weight: 600;
  color: var(--text);
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

td {
  padding: 0.5rem 0.75rem;
  border-top: 1px solid var(--line-soft);
  color: var(--text);
  font-size: 0.875rem;
  /* Tabular figures for aligned data columns */
  font-feature-settings: 'tnum' 1;
}

tbody tr {
  transition: background-color 0.15s ease;
}

tbody tr:hover {
  background: var(--bg);
}

.badge {
  display: inline-block;
  padding: 0.313rem 0.75rem;
  border-radius: var(--radius-sm);
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.025em;
}

/* Badge variant colors below are SEMANTIC (status/trend/priority) — kept
   literal so they preserve their data meaning; amber brand stays off them. */

.badge.success {
  background: #d1fae5;
  color: #065f46;
}

.badge.warning {
  background: #fed7aa;
  color: #92400e;
}

.badge.danger {
  background: #fecaca;
  color: #991b1b;
}

.badge.info {
  background: #dbeafe;
  color: #1e40af;
}

.badge.increasing {
  background: #d1fae5;
  color: #065f46;
}

.badge.decreasing {
  background: #fecaca;
  color: #991b1b;
}

.badge.stable {
  background: #e0e7ff;
  color: #3730a3;
}

.badge.high {
  background: #fecaca;
  color: #991b1b;
}

.badge.medium {
  background: #fed7aa;
  color: #92400e;
}

.badge.low {
  background: #dbeafe;
  color: #1e40af;
}

.loading {
  text-align: center;
  padding: var(--space-8);
  color: var(--muted);
  font-size: 0.938rem;
}

.error {
  background: #fef2f2;
  border: 1px solid #fecaca;
  color: #991b1b;
  padding: var(--space-4);
  border-radius: var(--radius);
  margin: var(--space-4) 0;
  font-size: 0.938rem;
}

/* ============================================================
   Collapsed rail (icons-only, ~64px). Text labels/subtitle are
   hidden and every item is centered on its icon; the amber active
   status-bar signature and the compact brand mark still render.
   Nav labels remain in the markup (via :title) as hover tooltips.
   This state is driven by the `collapsed` ref — used both for the
   manual toggle and as the small-screen responsive treatment.
   ============================================================ */
.sidebar.collapsed {
  width: 64px;
}

/* Chevron flips to point right (expand) when collapsed */
.sidebar.collapsed .toggle-icon {
  transform: rotate(180deg);
}

/* Brand: stack the mark and toggle, drop the text lockup */
.sidebar.collapsed .brand {
  flex-direction: column;
  gap: var(--space-2);
  padding: var(--space-5) var(--space-2) var(--space-4);
}

.sidebar.collapsed .brand-text {
  display: none;
}

/* Nav: center icons, hide labels */
.sidebar.collapsed .nav-list {
  padding: var(--space-4) var(--space-2);
}

.sidebar.collapsed .nav-item {
  justify-content: center;
  gap: 0;
  padding: var(--space-2);
}

.sidebar.collapsed .nav-item span {
  display: none;
}

/* Keep the amber active status-bar signature pinned to the left edge */
.sidebar.collapsed .nav-item.active::before {
  left: 0;
}

/* Footer: collapse locale + profile controls down to icon/avatar only */
.sidebar.collapsed .sidebar-footer {
  padding: var(--space-4) var(--space-2);
  align-items: center;
}

.sidebar.collapsed .language-button,
.sidebar.collapsed .profile-button {
  justify-content: center;
  padding: var(--space-2);
}

.sidebar.collapsed .language-label,
.sidebar.collapsed .profile-name,
.sidebar.collapsed .sidebar-footer .chevron {
  display: none;
}

/* ============================================================
   Responsive — the sidebar stays a LEFT rail at every width; below
   the breakpoint the JS forces the icons-only rail (see setup()).
   Here we only trim content padding so nothing overflows on small
   screens (verified at 375 / 768 / 1024 / 1440px).
   ============================================================ */
@media (max-width: 1024px) {
  .main-content {
    padding: var(--space-5) var(--space-5);
  }
}

@media (max-width: 600px) {
  .main-content {
    padding: var(--space-4) var(--space-4);
  }
}
</style>

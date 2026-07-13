<template>
  <div class="restocking">
    <div class="page-header">
      <h2>Restocking</h2>
      <p>Set a budget and let the system recommend which items to restock, based on demand forecast gaps.</p>
    </div>

    <div v-if="loading" class="loading">Loading demand forecast…</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else>
      <!-- Budget control -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">Available Budget</h3>
        </div>
        <div class="budget-control">
          <input
            type="range"
            class="budget-slider"
            :min="0"
            :max="maxBudget"
            :step="budgetStep"
            v-model.number="budget"
          />
          <div class="budget-readout">
            <div class="budget-amount">${{ budget.toLocaleString() }}</div>
            <div class="budget-hint">of ${{ maxBudget.toLocaleString() }} needed to fully restock</div>
          </div>
        </div>
      </div>

      <!-- Summary tiles -->
      <div class="stats-grid">
        <div class="stat-card info">
          <div class="stat-label">Items Recommended</div>
          <div class="stat-value">{{ recommendedItems.length }}</div>
        </div>
        <div class="stat-card success">
          <div class="stat-label">Allocated</div>
          <div class="stat-value">${{ allocated.toLocaleString() }}</div>
        </div>
        <div class="stat-card warning">
          <div class="stat-label">Remaining Budget</div>
          <div class="stat-value">${{ (budget - allocated).toLocaleString() }}</div>
        </div>
        <div class="stat-card danger">
          <div class="stat-label">Deferred (over budget)</div>
          <div class="stat-value">{{ deferredItems.length }}</div>
        </div>
      </div>

      <!-- Recommendations table -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">Restocking Recommendations</h3>
          <button
            class="place-order-btn"
            :disabled="recommendedItems.length === 0"
            @click="placeOrder"
          >
            Place Order
          </button>
        </div>

        <div v-if="lastOrderId" class="order-confirmation">
          ✓ Order <strong>{{ lastOrderId }}</strong> submitted — view it in the
          <router-link to="/orders">Orders</router-link> tab.
        </div>

        <div class="table-container">
          <table class="restock-table">
            <thead>
              <tr>
                <th>SKU</th>
                <th>Item</th>
                <th class="num">Current</th>
                <th class="num">Forecast</th>
                <th class="num">Gap</th>
                <th>Trend</th>
                <th class="num">Restock Qty</th>
                <th class="num">Est. Unit Cost</th>
                <th class="num">Line Total</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="rec in recommendations"
                :key="rec.sku"
                :class="{ deferred: !rec.included }"
              >
                <td><strong>{{ rec.sku }}</strong></td>
                <td>{{ rec.name }}</td>
                <td class="num">{{ rec.currentDemand }}</td>
                <td class="num">{{ rec.forecastedDemand }}</td>
                <td class="num">+{{ rec.gap }}</td>
                <td>
                  <span :class="['badge', trendClass(rec.trend)]">{{ rec.trend }}</span>
                </td>
                <td class="num">{{ rec.quantity }}</td>
                <td class="num">${{ rec.unitCost.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}</td>
                <td class="num"><strong>${{ rec.lineTotal.toLocaleString() }}</strong></td>
                <td>
                  <span :class="['badge', rec.included ? 'success' : 'warning']">
                    {{ rec.included ? 'In budget' : 'Deferred' }}
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { api } from '../api'
import { useRestocking } from '../composables/useRestocking'

// Lead time (days) applied per item based on demand trend. Increasing demand
// items are hardest to source quickly, so they carry the longest lead time.
const LEAD_TIME_BY_TREND = { increasing: 21, stable: 14, decreasing: 10 }

export default {
  name: 'Restocking',
  setup() {
    const { submitRestockingOrder } = useRestocking()

    const loading = ref(true)
    const error = ref(null)
    const forecasts = ref([])
    const skuCostMap = ref({})
    const avgUnitCost = ref(0)
    const budget = ref(0)
    const budgetStep = 1000
    const lastOrderId = ref(null)

    const loadData = async () => {
      try {
        loading.value = true
        error.value = null
        const [demand, inventory] = await Promise.all([
          api.getDemandForecasts(),
          api.getInventory()
        ])
        forecasts.value = demand

        // Build a SKU -> unit_cost map from inventory, plus an average used as
        // a fallback for forecast SKUs not present in inventory.
        const map = {}
        let sum = 0
        inventory.forEach((item) => {
          map[item.sku] = item.unit_cost
          sum += item.unit_cost
        })
        skuCostMap.value = map
        avgUnitCost.value = inventory.length ? sum / inventory.length : 50
      } catch (err) {
        error.value = 'Failed to load restocking data: ' + err.message
      } finally {
        loading.value = false
      }
    }

    // Estimated unit cost for a forecast item: real inventory cost when the SKU
    // matches, otherwise the inventory average (rounded to cents).
    const unitCostFor = (sku) => {
      const cost = skuCostMap.value[sku] ?? avgUnitCost.value
      return Math.round(cost * 100) / 100
    }

    // All restockable items (positive demand gap), each with quantity, unit
    // cost, and line total. Sorted by priority: increasing trend first, then
    // by the size of the demand gap.
    const restockableItems = computed(() => {
      const trendRank = { increasing: 0, stable: 1, decreasing: 2 }
      return forecasts.value
        .map((f) => {
          const gap = Math.max(f.forecasted_demand - f.current_demand, 0)
          const unitCost = unitCostFor(f.item_sku)
          return {
            sku: f.item_sku,
            name: f.item_name,
            currentDemand: f.current_demand,
            forecastedDemand: f.forecasted_demand,
            trend: f.trend,
            gap,
            quantity: gap,
            unitCost,
            lineTotal: Math.round(gap * unitCost)
          }
        })
        .filter((r) => r.gap > 0)
        .sort((a, b) => {
          const t = (trendRank[a.trend] ?? 3) - (trendRank[b.trend] ?? 3)
          return t !== 0 ? t : b.gap - a.gap
        })
    })

    const maxBudget = computed(() => {
      const total = restockableItems.value.reduce((s, r) => s + r.lineTotal, 0)
      return Math.max(Math.ceil(total / budgetStep) * budgetStep, budgetStep)
    })

    // Greedily flag each item as in-budget until the running total would exceed
    // the budget. Later items still show, marked "Deferred".
    const recommendations = computed(() => {
      let running = 0
      return restockableItems.value.map((r) => {
        const included = running + r.lineTotal <= budget.value
        if (included) running += r.lineTotal
        return { ...r, included }
      })
    })

    const recommendedItems = computed(() => recommendations.value.filter((r) => r.included))
    const deferredItems = computed(() => recommendations.value.filter((r) => !r.included))
    const allocated = computed(() => recommendedItems.value.reduce((s, r) => s + r.lineTotal, 0))

    const trendClass = (trend) => {
      const map = { increasing: 'danger', stable: 'info', decreasing: 'success' }
      return map[trend] || 'info'
    }

    const placeOrder = () => {
      const items = recommendedItems.value
      if (items.length === 0) return
      // Order-level lead time is the longest of any included item.
      const leadTimeDays = items.reduce(
        (max, r) => Math.max(max, LEAD_TIME_BY_TREND[r.trend] ?? 14),
        0
      )
      const order = submitRestockingOrder({
        items,
        total: allocated.value,
        leadTimeDays
      })
      lastOrderId.value = order.id
    }

    onMounted(async () => {
      await loadData()
      // Default to ~60% of what a full restock would cost.
      budget.value = Math.round((maxBudget.value * 0.6) / budgetStep) * budgetStep
    })

    return {
      loading,
      error,
      budget,
      budgetStep,
      maxBudget,
      recommendations,
      recommendedItems,
      deferredItems,
      allocated,
      trendClass,
      placeOrder,
      lastOrderId
    }
  }
}
</script>

<style scoped>
.budget-control {
  display: flex;
  align-items: center;
  gap: 2rem;
  padding: 0.5rem 0;
}

.budget-slider {
  flex: 1;
  accent-color: #3b82f6;
  height: 6px;
  cursor: pointer;
}

.budget-readout {
  min-width: 220px;
  text-align: right;
}

.budget-amount {
  font-size: 1.75rem;
  font-weight: 700;
  color: #0f172a;
}

.budget-hint {
  font-size: 0.813rem;
  color: #64748b;
}

.place-order-btn {
  background: #3b82f6;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 0.5rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s;
}

.place-order-btn:hover:not(:disabled) {
  background: #2563eb;
}

.place-order-btn:disabled {
  background: #cbd5e1;
  cursor: not-allowed;
}

.order-confirmation {
  margin: 0 0 1rem;
  padding: 0.75rem 1rem;
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  border-radius: 8px;
  color: #047857;
  font-size: 0.875rem;
}

.restock-table {
  width: 100%;
  border-collapse: collapse;
}

.restock-table th,
.restock-table td {
  padding: 0.625rem 0.75rem;
  border-bottom: 1px solid #f1f5f9;
  font-size: 0.875rem;
  text-align: left;
}

.restock-table th {
  color: #64748b;
  font-weight: 600;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}

.restock-table td.num,
.restock-table th.num {
  text-align: right;
  font-variant-numeric: tabular-nums;
}

.restock-table tr.deferred {
  opacity: 0.5;
}
</style>

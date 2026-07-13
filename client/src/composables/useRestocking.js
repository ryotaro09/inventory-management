import { ref } from 'vue'

// Module-level shared state: submitted restocking orders live here in memory
// so both the Restocking view (writer) and the Orders view (reader) see the
// same list. Not persisted — clears on full page reload, which is fine for a
// demo without a backend orders store.
const submittedOrders = ref([])

let _seq = 0

export function useRestocking() {
  // Create a submitted restocking order from the recommended lines.
  // Returns the created order so the caller can show a confirmation.
  const submitRestockingOrder = ({ items, total, leadTimeDays }) => {
    _seq += 1
    const now = new Date()
    const expected = new Date(now.getTime())
    expected.setDate(expected.getDate() + leadTimeDays)

    const order = {
      id: `RST-${now.getFullYear()}${String(_seq).padStart(3, '0')}`,
      created_date: now.toISOString(),
      expected_delivery: expected.toISOString(),
      lead_time_days: leadTimeDays,
      status: 'Submitted',
      items: items.map((it) => ({
        sku: it.sku,
        name: it.name,
        quantity: it.quantity,
        unit_cost: it.unitCost,
        line_total: it.lineTotal
      })),
      total
    }

    // newest first
    submittedOrders.value.unshift(order)
    return order
  }

  return {
    submittedOrders,
    submitRestockingOrder
  }
}

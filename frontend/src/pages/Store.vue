<template>
  <div class="p-6">
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-2xl font-semibold text-gray-800">Student Store</h1>
      <div class="relative cursor-pointer" @click="showCart = !showCart">
        <ShoppingCart class="h-6 w-6 text-gray-600" />
        <span v-if="cart.length > 0" class="absolute -top-2 -right-2 bg-red-500 text-white text-[10px] font-bold px-1.5 py-0.5 rounded-full">
          {{ cart.length }}
        </span>
      </div>
    </div>

    <!-- Cart Sidebar/Modal (Simple) -->
    <div v-if="showCart" class="fixed inset-y-0 right-0 w-80 bg-white shadow-xl z-50 p-6 border-l border-gray-200">
      <div class="flex items-center justify-between mb-6">
        <h2 class="text-xl font-bold">Your Cart</h2>
        <X @click="showCart = false" class="h-5 w-5 cursor-pointer text-gray-500" />
      </div>
      <div v-if="cart.length === 0" class="text-gray-500">Cart is empty.</div>
      <div v-else class="flex flex-col h-[calc(100%-120px)]">
        <div class="overflow-y-auto space-y-4">
          <div v-for="(item, index) in cart" :key="index" class="flex justify-between items-center border-b pb-2">
            <div>
              <div class="font-medium text-sm">{{ item.item_name }}</div>
              <div class="text-xs text-gray-500">{{ item.valuation_rate }}</div>
            </div>
            <Trash2 @click="removeFromCart(index)" class="h-4 w-4 text-red-400 cursor-pointer" />
          </div>
        </div>
        <div class="mt-auto pt-6 border-t">
          <div class="flex justify-between font-bold mb-4">
            <span>Total:</span>
            <span>{{ cartTotal }}</span>
          </div>
          <Button variant="primary" class="w-full" @click="checkout">Checkout</Button>
        </div>
      </div>
    </div>

    <div v-if="items.loading" class="text-center text-gray-500 mt-20">
      <LoadingIndicator class="h-8 w-8 mx-auto mb-2" />
      Loading merchandise...
    </div>
    <div v-else-if="items.data.length === 0" class="text-center text-gray-500 mt-20">No merchandise found.</div>
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <Card v-for="item in items.data" :key="item.name" class="flex flex-col h-full hover:shadow-md transition-shadow">
        <template #header>
          <div class="font-bold text-lg leading-tight">{{ item.item_name }}</div>
          <div class="text-xs text-gray-400 mt-1 uppercase tracking-wider">Item: {{ item.item_code }}</div>
        </template>
        <template #body>
          <div class="text-sm text-gray-600 line-clamp-2 mb-6 h-10">{{ item.description || 'No description available.' }}</div>
          <div class="flex items-center justify-between mt-auto">
            <div class="flex flex-col">
              <span class="text-xs text-gray-400">Price</span>
              <span class="text-xl font-black text-gray-900 leading-none">
                {{ item.valuation_rate }}
              </span>
            </div>
            <Button variant="primary" size="sm" @click="addToCart(item)" class="px-4">
              Add
            </Button>
          </div>
        </template>
      </Card>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { createResource, Button, Card, LoadingIndicator } from 'frappe-ui'
import { ShoppingCart, X, Trash2 } from 'lucide-vue-next'

const showCart = ref(false)
const cart = ref([])

const items = createResource({
  url: 'frappe.client.get_list',
  params: {
    doctype: 'Item',
    fields: ['name', 'item_code', 'item_name', 'description', 'valuation_rate', 'standard_rate'],
    filters: {
      'item_group': 'Student Merch',
    }
  },
  auto: true,
})

const cartTotal = computed(() => {
  const total = cart.value.reduce((sum, item) => sum + (parseFloat(item.valuation_rate) || 0), 0)
  return total.toFixed(2)
})

const addToCart = (item) => {
  cart.value.push(item)
  // Show a small toast or notification if needed
}

const removeFromCart = (index) => {
  cart.value.splice(index, 1)
}

const checkout = () => {
  // Integrate with ERPNext Sales Order/Web Shop
  alert(`Proceeding to checkout with ${cart.value.length} items. Total: ${cartTotal.value}`)
}
</script>

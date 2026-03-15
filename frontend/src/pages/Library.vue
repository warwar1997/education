<template>
  <div class="p-6">
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-2xl font-semibold text-gray-800">Library</h1>
    </div>
    <div v-if="books.loading" class="text-center text-gray-500">Loading books...</div>
    <div v-else-if="books.data.length === 0" class="text-center text-gray-500">No books found.</div>
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <Card v-for="book in books.data" :key="book.name" class="flex flex-col h-full">
        <template #header>
          <div class="font-bold text-lg mb-2">{{ book.book_name }}</div>
          <div class="text-sm text-gray-500 mb-2">By {{ book.author }}</div>
        </template>
        <template #body>
          <div class="text-sm text-gray-700 line-clamp-3 mb-4">{{ book.description }}</div>
          <div class="flex items-center justify-between mt-auto pt-4 border-t border-gray-100">
            <span class="text-xs font-medium px-2 py-1 rounded" :class="book.available_quantity > 0 ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'">
              {{ book.available_quantity > 0 ? 'Available: ' + book.available_quantity : 'Out of stock' }}
            </span>
          </div>
        </template>
      </Card>
    </div>
  </div>
</template>

<script setup>
import { createResource, Card } from 'frappe-ui'

const books = createResource({
  url: 'frappe.client.get_list',
  params: {
    doctype: 'Library Book',
    fields: ['name', 'book_name', 'author', 'description', 'available_quantity'],
  },
  auto: true,
})
</script>

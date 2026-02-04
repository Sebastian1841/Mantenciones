<template>
  <div
    class="w-full min-h-screen bg-gray-100/80
           px-3 sm:px-4 lg:px-6 py-4
           overflow-y-auto"
  >
    <div
      class="w-full max-w-[1400px] mx-auto
             min-h-full
             flex flex-col gap-4"
    >
      <!-- HEADER -->
      <div class="shrink-0">
        <DashboardHeader />
      </div>

      <!-- CONTENIDO -->
      <div class="flex-1 flex">
        <DashboardKpis class="w-full" />
      </div>
    </div>
  </div>
</template>

<script setup>
import DashboardHeader from "@/components/DashboardUi/DashboardHeader.vue"
import DashboardKpis from "@/components/DashboardUi/DashboardKpis.vue"
</script>

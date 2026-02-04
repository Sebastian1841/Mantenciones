<template>
  <div class="p-2 sm:p-4 w-full flex flex-col gap-4">

    <!-- ================= HEADER ================= -->
    <div class="flex flex-col xl:flex-row justify-between items-start xl:items-center gap-4">

      <!-- BUSCADOR + INFO -->
      <div class="flex w-full xl:w-2/3 flex-col sm:flex-row gap-3 items-start sm:items-center">

        <!-- BUSCADOR -->
        <div
          class="flex w-full sm:flex-1 min-w-0 border border-gray-300 rounded-xl overflow-hidden bg-white shadow-inner">
          <div class="flex items-center justify-center px-3 bg-gray-100 text-gray-500">
            <SvgIcon name="search" class="w-4 h-4" />
          </div>

          <input v-model="search" placeholder="Buscar patente…" class="flex-1 min-w-[240px] p-2 text-sm text-gray-900 placeholder-gray-400
                   focus:outline-none focus:ring-2 focus:ring-[#ff6600]/40" />

          <button v-if="hasSearch" @click="clearSearch" class="px-4 bg-[#ff6600] hover:bg-[#e65500]
                   text-white text-xs font-semibold transition whitespace-nowrap">
            Limpiar
          </button>
        </div>

        <!-- INFO + ORDEN -->
        <div class="flex items-center justify-between gap-4 w-full sm:w-auto text-xs">
          <div class="text-gray-600 whitespace-nowrap">
            Total vehículos:
            <span class="font-bold ml-1">{{ mantenciones.length }}</span>
          </div>

          <button @click="toggleSort" class="flex items-center justify-center px-3 py-1.5 rounded-lg text-xs font-semibold
                   border shadow-sm transition w-[200px]" :class="sortIndex === 0
                    ? 'bg-emerald-600 text-white border-emerald-700 hover:bg-emerald-700'
                    : sortIndex === 1
                      ? 'bg-amber-500 text-white border-amber-600 hover:bg-amber-600'
                      : 'bg-red-600 text-white border-red-700 hover:bg-red-700'">
            Ordenar por: {{ priorityOrders[sortIndex][0] }}
          </button>
        </div>
      </div>

      <!-- ================= KPIs ================= -->
      <div class="flex gap-2 flex-wrap justify-center xl:justify-end">

        <button @click="setFilter('OK')" class="flex flex-col items-center justify-center px-3 py-2 rounded-xl min-w-[80px]
                 bg-emerald-50 border border-emerald-300 text-emerald-800 shadow-inner transition"
          :class="activeFilter === 'OK' ? 'ring-2 ring-emerald-500 shadow-lg' : ''">
          <span class="text-xs uppercase">Al día</span>
          <span class="text-xl font-extrabold">{{ totalVerde }}</span>
        </button>

        <button @click="setFilter('Próxima mantención')" class="flex flex-col items-center justify-center px-3 py-2 rounded-xl min-w-[80px]
                 bg-amber-50 border border-amber-300 text-amber-800 shadow-inner transition"
          :class="activeFilter === 'Próxima mantención' ? 'ring-2 ring-amber-500 shadow-lg' : ''">
          <span class="text-xs uppercase">Próximas</span>
          <span class="text-xl font-extrabold">{{ totalAmarillo }}</span>
        </button>

        <button @click="setFilter('Requiere mantención')" class="flex flex-col items-center justify-center px-3 py-2 rounded-xl min-w-[80px]
                 bg-red-50 border border-red-300 text-red-800 shadow-inner transition"
          :class="activeFilter === 'Requiere mantención' ? 'ring-2 ring-red-500 shadow-lg' : ''">
          <span class="text-xs uppercase">Vencidas</span>
          <span class="text-xl font-extrabold">{{ totalRojo }}</span>
        </button>
      </div>
    </div>

    <!-- ================= LISTADO ================= -->
    <div class="space-y-2 max-h-[520px] overflow-y-auto pr-1">

      <div v-for="(item, idx) in paginatedData" :key="idx" class="bg-white rounded-xl border border-gray-200 shadow-sm p-3
               transition hover:shadow-md hover:ring-2 hover:ring-[#ff6600]/40">
        <div class="flex flex-col sm:flex-row items-center justify-between gap-3">

          <!-- INFO + ESTADO -->
          <div class="flex items-center justify-between w-full gap-4">

            <!-- IZQUIERDA: ICONO + PATENTE -->
            <div class="flex items-center gap-4">

              <img :src="item.estado === 'OK'
                ? 'https://sinergygroup.cl/Mantenciones/img/verde.png'
                : item.estado === 'Próxima mantención'
                  ? 'https://sinergygroup.cl/Mantenciones/img/amarillo.png'
                  : 'https://sinergygroup.cl/Mantenciones/img/rojo.png'" class="w-8" />

              <div class="flex flex-col items-center text-center w-28">
                <p class="text-sm font-extrabold text-[#102372]">
                  {{ item.patente }}
                </p>
                <p class="text-[10px] text-gray-500">
                  {{ formatOdometro(item.odometro) }} Km
                </p>
              </div>
            </div>

            <!-- DERECHA: BADGE ESTADO -->
            <div class="hidden sm:flex items-center">

              <!-- OK -->
              <span v-if="item.estado === 'OK'" class="inline-flex items-center justify-center gap-1
             rounded-full px-3 py-1 text-xs font-semibold
             bg-emerald-50 text-emerald-800
             border border-emerald-300
             shadow-inner
             min-w-[110px]">
                <SvgIcon name="ok" class="w-3 h-3" />
                <span>Al día</span>
              </span>

              <!-- PRÓXIMA -->
              <span v-else-if="item.estado === 'Próxima mantención'" class="inline-flex items-center justify-center gap-1
             rounded-full px-3 py-1 text-xs font-semibold
             bg-amber-50 text-amber-800
             border border-amber-300
             shadow-inner
             min-w-[110px]">
                <SvgIcon name="proxima" class="w-3 h-3" />
                <span>Próximo</span>
              </span>

              <!-- VENCIDA -->
              <span v-else class="inline-flex items-center justify-center gap-1
             rounded-full px-3 py-1 text-xs font-semibold
             bg-red-50 text-red-800
             border border-red-300
             shadow-inner
             min-w-[110px]">
                <SvgIcon name="vencida" class="w-3 h-3" />
                <span>Vencida</span>
              </span>

            </div>
          </div>


          <!-- ACCIONES -->
          <div class="flex gap-2 w-full sm:w-auto">
            <button @click="$emit('ver-mantenciones', item)" class="flex-1 sm:flex-none flex items-center justify-center gap-1 px-3 py-1.5
                     rounded-lg bg-blue-600 hover:bg-blue-700
                     text-white text-xs font-medium transition">
              <SvgIcon name="eye" class="w-3 h-3" />
              Ver
            </button>

            <button @click="$emit('agregar-mantencion', item)" class="flex-1 sm:flex-none flex items-center justify-center gap-1 px-3 py-1.5
                     rounded-lg bg-[#ff6600] hover:bg-[#e65500]
                     text-white text-xs font-medium transition">
              <SvgIcon name="plus" class="w-3 h-3" />
              Agregar
            </button>
          </div>
        </div>
      </div>

      <!-- EMPTY -->
      <div v-if="filteredData.length === 0" class="text-center py-6 text-gray-500 border border-dashed rounded-xl">
        No se encontraron vehículos que coincidan con la búsqueda.
      </div>
    </div>
  </div>
</template>


<script>
import SvgIcon from '@/components/icons/SvgIcon.vue'

export default {
  name: "MantencionesCards",
  components: { SvgIcon },
  props: { mantenciones: { type: Array, default: () => [] } },
  data() {
    return {
      search: "",
      debouncedSearch: "",
      currentPage: 1,
      rowsPerPage: 5,
      sortIndex: 0,
      activeFilter: null,
      priorityOrders: [
        ['Al día', 'Próxima mantención', 'Requiere mantención'],
        ['Próxima mantención', 'Requiere mantención', 'OK'],
        ['Requiere mantención', 'OK', 'Próxima mantención']
      ],
    }
  },
  computed: {
    hasSearch() {
      return !!this.search || !!this.debouncedSearch
    },
    filteredData() {
      let data = this.mantenciones

      if (this.debouncedSearch) {
        data = data.filter(item =>
          item.patente.toLowerCase().includes(this.debouncedSearch)
        )
      }

      if (this.activeFilter) {
        data = data.filter(item => item.estado === this.activeFilter)
      }

      const order = this.priorityOrders[this.sortIndex]
      return [...data].sort(
        (a, b) => order.indexOf(a.estado) - order.indexOf(b.estado)
      )
    },
    totalPages() {
      return Math.max(1, Math.ceil(this.filteredData.length / this.rowsPerPage))
    },
    paginatedData() {
      const start = (this.currentPage - 1) * this.rowsPerPage
      return this.filteredData.slice(start, start + this.rowsPerPage)
    },
    totalVerde() {
      return this.mantenciones.filter(m => m.estado === 'OK').length
    },
    totalAmarillo() {
      return this.mantenciones.filter(m => m.estado === 'Próxima mantención').length
    },
    totalRojo() {
      return this.mantenciones.filter(m => m.estado === 'Requiere mantención').length
    }
  },
  watch: {
    search(val) {
      clearTimeout(this._debounceTimeout)
      this._debounceTimeout = setTimeout(() => {
        this.debouncedSearch = val.trim().toLowerCase()
        this.currentPage = 1
      }, 300)
    },
    filteredData() {
      if (this.currentPage > this.totalPages) this.currentPage = 1
    }
  },
  methods: {
    toggleSort() {
      this.sortIndex = (this.sortIndex + 1) % this.priorityOrders.length
      this.currentPage = 1
    },
    formatOdometro(valor) {
      const num = parseFloat(valor)
      return isNaN(num)
        ? '0.00'
        : num.toLocaleString('es-CL', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
    },
    clearSearch() {
      this.search = ""
      this.debouncedSearch = ""
    },
    setFilter(estado) {
      this.activeFilter = this.activeFilter === estado ? null : estado
      this.search = ""
      this.debouncedSearch = ""
      this.currentPage = 1
    }
  }
}
</script>

<style scoped></style>

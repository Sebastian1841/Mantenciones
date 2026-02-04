<template>
  <div class="p-2">
    <MantencionesTable :mantenciones="mantenciones" @ver-mantenciones="verMantenciones"
      @agregar-mantencion="abrirModal" />

    <ModalAgregar :show-add-modal="showAddModal" :selected-patente="patenteSeleccionada"
      :mantenciones="mantencionesPorPatente[patenteSeleccionada] || []" :selected-mantencion="mantencionSeleccionada"
      :km-actual="selectedVehiculo?.odometro || 0" @close="cerrarModal" @save="guardarMantencion" />

    <ModalVerMantenciones v-if="showVerModal" :patente="patenteSeleccionada"
      :mantenciones="mantencionesPorPatente[patenteSeleccionada] || []"
      :odometro-actual="selectedVehiculo?.odometro || 0" :horometros-actuales="horometrosActuales"
      @close="showVerModal = false" @editar="editarMantencion" @eliminar="eliminarMantencion" />
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from "vue"
import { useRoute } from "vue-router"

import MantencionesTable from "@/components/MantencionesUi/MantencionesTable.vue"
import ModalAgregar from "@/components/MantencionesUi/ModalAgregar.vue"
import ModalVerMantenciones from "@/components/MantencionesUi/ModalVerMantenciones.vue"

// ==================================================
// 🔐 CONTEXTO EMPRESA (CLAVE DEL SISTEMA)
// ==================================================
const route = useRoute()
const empresaId = route.params.empresaId

console.log("Mantenciones → empresa:", empresaId)

// ==================================================
// 🔹 ESTADO POR EMPRESA (SIMULACIÓN BACKEND)
// ==================================================
const dataPorEmpresa = reactive({})

function initEmpresa(id) {
  if (!dataPorEmpresa[id]) {
    dataPorEmpresa[id] = {
      vehiculos: [
        { patente: "GHI901 - N°1", odometro: 12500, estado: "OK" },
        { patente: "JKL234 - N°2", odometro: 98500, estado: "Requiere mantención" },
        { patente: "MNO567 - N°3", odometro: 35000, estado: "Próxima mantención" }
      ],
      mantencionesPorPatente: {}
    }
  }
}

// ==================================================
// 🔹 VARIABLES REACTIVAS
// ==================================================
const mantenciones = ref([])
const mantencionesPorPatente = reactive({})

const patenteSeleccionada = ref("")
const selectedVehiculo = ref(null)
const mantencionSeleccionada = ref(null)

const showAddModal = ref(false)
const showVerModal = ref(false)

const horometrosActuales = {
  "ABC123": 145,
  "XYZ789": 230,
  "DEF456": 87
}

// ==================================================
// 🔹 INIT
// ==================================================
onMounted(() => {
  initEmpresa(empresaId)

  mantenciones.value = dataPorEmpresa[empresaId].vehiculos
  Object.assign(
    mantencionesPorPatente,
    dataPorEmpresa[empresaId].mantencionesPorPatente
  )
})

// ==================================================
// 🔹 MODALES
// ==================================================
function abrirModal(item) {
  selectedVehiculo.value = item
  patenteSeleccionada.value = item.patente

  if (!mantencionesPorPatente[item.patente]) {
    mantencionesPorPatente[item.patente] = []
  }

  mantencionSeleccionada.value = null
  showAddModal.value = true
}

function cerrarModal() {
  showAddModal.value = false
  selectedVehiculo.value = null
  mantencionSeleccionada.value = null
}

function verMantenciones(item) {
  patenteSeleccionada.value = item.patente
  showVerModal.value = true
}

// ==================================================
// 🔹 CRUD MANTENCIONES
// ==================================================
function guardarMantencion(maintenance) {
  const patente = patenteSeleccionada.value

  if (!mantencionesPorPatente[patente]) {
    mantencionesPorPatente[patente] = []
  }

  const lista = mantencionesPorPatente[patente]

  if (mantencionSeleccionada.value !== null) {
    lista[mantencionSeleccionada.value] = maintenance
  } else {
    lista.push(maintenance)
  }

  actualizarEstadoVehiculo(patente)
  cerrarModal()
}

function editarMantencion(idx) {
  const patente = patenteSeleccionada.value
  const vehiculo = mantenciones.value.find(v => v.patente === patente)

  mantencionSeleccionada.value = idx
  selectedVehiculo.value = vehiculo ? { ...vehiculo } : { patente, odometro: 0 }
  showAddModal.value = true
}

function eliminarMantencion(idx) {
  const patente = patenteSeleccionada.value
  mantencionesPorPatente[patente].splice(idx, 1)
  actualizarEstadoVehiculo(patente)
}

// ==================================================
// 🔹 ESTADOS
// ==================================================
function actualizarEstadoVehiculo(patente) {
  const lista = mantencionesPorPatente[patente]

  if (!lista || lista.length === 0) {
    cambiarEstado(patente, "OK")
    return
  }

  if (lista.some(m => m.estado === "Requiere mantención")) {
    cambiarEstado(patente, "Requiere mantención")
  } else if (lista.some(m => m.estado === "Próxima mantención")) {
    cambiarEstado(patente, "Próxima mantención")
  } else {
    cambiarEstado(patente, "OK")
  }
}

function cambiarEstado(patente, nuevoEstado) {
  const vehiculo = mantenciones.value.find(v => v.patente === patente)
  if (vehiculo) {
    vehiculo.estado = nuevoEstado
  }
}
</script>

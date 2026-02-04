<template>
  <!-- 🔑 UN SOLO ROOT -->
  <div>
    <!-- Modal multi-paso -->
    <div v-if="showAddModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-[60] p-2 sm:p-4">
      <div class="bg-white text-gray-900 rounded-lg relative flex flex-col
               w-full max-w-full sm:max-w-3xl
               p-4 sm:p-6 border border-gray-300 shadow-xl
               overflow-auto max-h-[90vh]">
        <!-- Cerrar -->
        <button @click="cancel" class="absolute top-4 right-4 p-2 rounded hover:bg-gray-200 transition">
          <SvgIcon name="close" class="w-6 h-6" />
        </button>

        <!-- Volver -->
        <button v-if="step === 2" @click="step = 1"
          class="absolute top-4 left-4 p-2 rounded hover:bg-gray-200 transition">
          <SvgIcon name="arrow-left" class="w-6 h-6" />
        </button>

        <!-- Título -->
        <h2 class="text-2xl font-bold mb-4 text-center text-[#102372]">
          {{
            step === 1
              ? 'Seleccionar Template'
              : `Agregar Mantención Vehículo (${selectedPatente})`
          }}
        </h2>

        <span class="h-px bg-gray-300 mb-4"></span>

        <!-- PASO 1 -->
        <StepTemplates v-if="step === 1" :templates="paginatedTemplates" :selectedTemplate="selectedTemplate"
          :currentPage="currentPage" :totalPages="totalPages" @select="selectTemplate" @delete="eliminarTemplate"
          @add="abrirModalAgregarTipo" @prev="prevPage" @next="nextPage" />

        <!-- PASO 2 -->
        <StepFormulario v-else :maintenance="maintenance" :selectedTemplate="selectedTemplate"
          @submit="saveMaintenance" />

        <!-- BOTONES -->
        <div class="flex flex-col sm:flex-row justify-between mt-6 gap-2 w-full">
          <button @click="cancel" class="w-full sm:w-[48%] bg-gray-300 hover:bg-gray-400 px-4 py-2 rounded">
            Cancelar
          </button>

          <button v-if="step === 1" @click="goToNextStep" :disabled="!selectedTemplate" class="w-full sm:w-[48%] px-4 py-2 rounded font-semibold
                   bg-[#102372] text-white disabled:opacity-50">
            Siguiente
          </button>

          <button v-else @click="saveMaintenance" class="w-full sm:w-[48%] px-4 py-2 rounded font-semibold
                   bg-[#102372] text-white">
            Guardar
          </button>
        </div>
      </div>
    </div>

    <!-- SUB MODAL -->
    <ModalMantencionType v-if="showModalAgregarTipo" @close="showModalAgregarTipo = false" @save="agregarNuevoTipo" />
  </div>
</template>

<script>
import SvgIcon from '@/components/icons/SvgIcon.vue'
import ModalMantencionType from '@/components/MantencionesUi/ModalMantencionType.vue'
import StepTemplates from './StepTemplates.vue'
import StepFormulario from './StepFormulario.vue'
import { nextTick } from 'vue'

const EMPTY_MAINTENANCE = () => ({
  name: '',
  type: '',
  km: '',
  fechaUltima: '',
  intervalo: '',
  alerta: '',
  email: '',
  details: ''
})

export default {
  name: 'ModalAgregar',

  components: {
    SvgIcon,
    ModalMantencionType,
    StepTemplates,
    StepFormulario
  },

  emits: ['close', 'save'],

  props: {
    showAddModal: Boolean,
    selectedPatente: String,
    mantenciones: Array,
    kmActual: Number
  },

  data() {
    return {
      step: 1,
      templatesPerPage: 5,
      currentPage: 1,

      templates: [
        {
          id: 1,
          name: 'Revisión Tecnica',
          type: 'Por Tiempo',
          description: 'Verificación completa del vehículo según normativa vigente',
          used: false
        },
        {
          id: 2,
          name: 'Permiso de Circulación',
          type: 'Por Tiempo',
          description: 'Gestión y control del permiso de circulación anual del vehículo',
          used: false
        },
        {
          id: 3,
          name: 'Cambio de Neumáticos',
          type: 'Por Odómetro',
          description: 'Rotación, balanceo y revisión del desgaste de neumáticos',
          used: false
        },
        {
          id: 4,
          name: 'Cambio de Aceite',
          type: 'Por Odómetro',
          description: 'Sustitución de aceite y filtro para mantener el motor en condiciones óptimas',
          used: false
        },
        {
          id: 5,
          name: 'Cambio de Filtro de Aire',
          type: 'Por Odómetro',
          description: 'Reemplazo del filtro de aire para mejorar la combustión y eficiencia del motor',
          used: false
        }
      ],


      selectedTemplate: null,
      maintenance: EMPTY_MAINTENANCE(),
      showModalAgregarTipo: false
    }
  },

  computed: {
    totalPages() {
      return Math.ceil(this.templates.length / this.templatesPerPage)
    },

    paginatedTemplates() {
      const start = (this.currentPage - 1) * this.templatesPerPage
      return this.templates.slice(start, start + this.templatesPerPage)
    }
  },

  methods: {
    // 🔄 RESET TOTAL
    resetModal() {
      this.step = 1
      this.currentPage = 1
      this.selectedTemplate = null
      this.maintenance = EMPTY_MAINTENANCE()
    },

    // 🔒 MARCAR DUPLICADOS
    syncUsedTemplates() {
      const usados = this.mantenciones.map(m =>
        (m.nombre || m.name || '').toLowerCase().trim()
      )

      this.templates.forEach(t => {
        t.used = usados.includes(t.name.toLowerCase())
      })
    },

    // 📄 PAGINACIÓN
    prevPage() {
      if (this.currentPage > 1) {
        this.currentPage--
      }
    },

    nextPage() {
      if (this.currentPage < this.totalPages) {
        this.currentPage++
      }
    },

    // 🗑️ ELIMINAR TEMPLATE
    eliminarTemplate(template) {
      this.templates = this.templates.filter(t => t.id !== template.id)

      if (this.selectedTemplate?.id === template.id) {
        this.selectedTemplate = null
      }

      // Ajustar página si quedó vacía
      if (this.currentPage > this.totalPages) {
        this.currentPage = this.totalPages || 1
      }
    },

    selectTemplate(template) {
      if (template.used) return

      this.selectedTemplate = template
      this.maintenance = {
        ...EMPTY_MAINTENANCE(),
        name: template.name,
        type: template.type
      }
    },

    goToNextStep() {
      if (!this.selectedTemplate) return
      this.step = 2
    },

    cancel() {
      this.resetModal()
      this.$emit('close')
    },

    saveMaintenance() {
      const tipo = this.maintenance.type
      const intervalo = Number(this.maintenance.intervalo)
      const alerta = Number(this.maintenance.alerta)

      let ultimo, actual, estado

      if (tipo === 'Por Odómetro') {
        ultimo = Number(this.maintenance.km)
        actual = Number(this.kmActual)

        const diff = actual - ultimo
        if (diff < intervalo - alerta) estado = 'OK'
        else if (diff < intervalo) estado = 'Próxima mantención'
        else estado = 'Requiere mantención'
      } else {
        ultimo = this.maintenance.fechaUltima
        actual = new Date().toISOString().split('T')[0]

        const dias = Math.floor(
          (new Date(actual) - new Date(ultimo)) / 86400000
        )

        if (dias < intervalo - alerta) estado = 'OK'
        else if (dias < intervalo) estado = 'Próxima mantención'
        else estado = 'Requiere mantención'
      }

      this.$emit('save', {
        nombre: this.maintenance.name,
        tipo,
        intervalo,
        alerta,
        email: this.maintenance.email,
        ultimo,
        actual,
        estado,
        fechaCreacion: new Date().toISOString()
      })

      this.resetModal()
      this.$emit('close')
    },

    abrirModalAgregarTipo() {
      this.showModalAgregarTipo = true
    },

    agregarNuevoTipo(nuevo) {
      this.templates.push({
        id: Date.now(),
        name: nuevo.name,
        type: nuevo.type,
        description: nuevo.description,
        used: false
      })
      this.showModalAgregarTipo = false
    }
  },

  watch: {
    showAddModal(val, oldVal) {
      if (val && !oldVal) {
        this.resetModal()
        nextTick(this.syncUsedTemplates)
      }
    }

  }
}
</script>

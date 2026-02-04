<template>
  <form @submit.prevent="$emit('submit')" class="w-full space-y-6">
    <!-- =========================
         INFO FIJA
    ========================== -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
      <!-- Nombre -->
      <div>
        <label class="block text-xs text-gray-500 mb-1">Nombre</label>
        <input type="text" v-model="maintenance.name" disabled placeholder="Tipo de mantención" class="w-full bg-gray-100 border border-gray-200 rounded-md px-3 py-2
                 text-sm text-gray-700" />
      </div>

      <!-- Tipo -->
      <div>
        <label class="block text-xs text-gray-500 mb-1">Tipo</label>
        <input type="text" v-model="maintenance.type" disabled placeholder="Por tiempo / kilometraje" class="w-full bg-gray-100 border border-gray-200 rounded-md px-3 py-2
                 text-sm text-gray-700" />
      </div>
    </div>

    <!-- Divider -->
    <div class="h-px bg-gray-200"></div>

    <!-- =========================
         CONFIGURACIÓN
    ========================== -->
    <div class="grid grid-cols-1 sm:grid-cols-3 gap-5">
      <!-- Intervalo -->
      <div>
        <label class="block text-xs text-gray-500 mb-1">Intervalo</label>
        <input type="number" min="1" v-model.number="maintenance.intervalo"
          :placeholder="isOdometro ? 'Ej: 5.000 km' : 'Ej: 180 días'" class="w-full bg-white border border-gray-300 rounded-md px-3 py-2
                 text-sm
                 focus:outline-none focus:border-[#102372] focus:ring-1 focus:ring-[#102372]/30" required />
      </div>

      <!-- Alerta -->
      <div>
        <label class="block text-xs text-gray-500 mb-1">Alerta previa</label>
        <input type="number" min="1" v-model.number="maintenance.alerta"
          :placeholder="isOdometro ? 'Ej: 300 km antes' : 'Ej: 15 días antes'" class="w-full bg-white border border-gray-300 rounded-md px-3 py-2
                 text-sm
                 focus:outline-none focus:border-[#102372] focus:ring-1 focus:ring-[#102372]/30" required />
      </div>

      <!-- Último registro -->
      <div>
        <label class="block text-xs text-gray-500 mb-1">
          {{ ultimoCampoLabel }}
        </label>
        <input v-model="ultimoCampoValue" :type="isOdometro ? 'number' : 'date'" :min="isOdometro ? 1 : null"
          :placeholder="isOdometro ? 'Kilometraje actual' : ''" class="w-full bg-white border border-gray-300 rounded-md px-3 py-2
                 text-sm
                 focus:outline-none focus:border-[#102372] focus:ring-1 focus:ring-[#102372]/30" required />
      </div>
    </div>

    <!-- =========================
         NOTIFICACIONES
    ========================== -->
    <div class="pt-4 border-t border-gray-200 space-y-4">
      <div class="text-sm font-semibold text-gray-700">
        Notificaciones
      </div>

      <!-- EMAIL -->
      <div class="flex items-start justify-between gap-4">
        <div class="flex-1">
          <p class="text-sm text-gray-800">Email</p>
          <p class="text-xs text-gray-400">
            Se enviarán alertas automáticas
          </p>

          <input v-if="maintenance.notificaciones.email.enabled" type="email" placeholder="correo@empresa.cl"
            v-model="maintenance.notificaciones.email.value" class="mt-2 w-full bg-white border border-gray-300 rounded-md px-3 py-2
                   text-sm
                   focus:outline-none focus:border-[#102372] focus:ring-1 focus:ring-[#102372]/30" required />
        </div>

        <input type="checkbox" v-model="maintenance.notificaciones.email.enabled"
          class="accent-[#102372] scale-110 mt-1" />
      </div>

      <!-- WHATSAPP -->
      <div class="flex items-start justify-between gap-4">
        <div class="flex-1">
          <p class="text-sm text-gray-800">WhatsApp</p>
          <p class="text-xs text-gray-400">
            Mensajes directos al teléfono
          </p>

          <input v-if="maintenance.notificaciones.whatsapp.enabled" type="tel" placeholder="+56912345678"
            v-model="maintenance.notificaciones.whatsapp.value" class="mt-2 w-full bg-white border border-gray-300 rounded-md px-3 py-2
                   text-sm
                   focus:outline-none focus:border-green-600 focus:ring-1 focus:ring-green-600/30" required />
        </div>

        <input type="checkbox" v-model="maintenance.notificaciones.whatsapp.enabled"
          class="accent-green-600 scale-110 mt-1" />
      </div>
    </div>
  </form>
</template>


<script>
export default {
  name: 'StepFormulario',

  props: {
    maintenance: {
      type: Object,
      required: true
    },
    selectedTemplate: {
      type: Object,
      required: true
    }
  },

  emits: ['submit'],

  computed: {
    isOdometro() {
      return (
        this.selectedTemplate?.type === 'Por Odómetro' ||
        this.selectedTemplate?.type === 'Por Horómetro'
      )
    },

    ultimoCampoLabel() {
      return this.isOdometro
        ? 'Último Kilometraje'
        : 'Fecha Última Mantención'
    },

    ultimoCampoValue: {
      get() {
        return this.isOdometro
          ? this.maintenance.km
          : this.maintenance.fechaUltima
      },
      set(val) {
        if (this.isOdometro) {
          this.maintenance.km = val
        } else {
          this.maintenance.fechaUltima = val
        }
      }
    }
  },

  created() {
    // ✅ Inicialización compatible con Vue 3
    if (!this.maintenance.notificaciones) {
      this.maintenance.notificaciones = {
        email: {
          enabled: true,   // activo por defecto
          value: ''
        },
        whatsapp: {
          enabled: false,
          value: ''
        }
      }
    }
  }
}
</script>

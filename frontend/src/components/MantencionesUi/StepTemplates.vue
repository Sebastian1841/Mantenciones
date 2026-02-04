<template>
    <div class="flex flex-col items-center gap-4 py-4 w-full">
        <div class="flex justify-center gap-4 flex-wrap w-full">

            <!-- TEMPLATES -->
            <div v-for="template in templates" :key="template.id" @click="!template.used && $emit('select', template)"
                :class="[
                    'relative group p-4 sm:p-6 w-full sm:w-48 md:w-56 rounded-lg border text-center transition-all',
                    template.used
                        ? 'border-gray-400 bg-gray-200 opacity-60 cursor-not-allowed'
                        : selectedTemplate?.id === template.id
                            ? 'border-[#ff6600] bg-orange-50 cursor-pointer'
                            : 'border-gray-300 hover:bg-gray-100 cursor-pointer'
                ]">
                <h3 class="text-lg font-semibold mb-2">
                    {{ template.name }}
                </h3>

                <p class="text-gray-600 text-sm mb-2">
                    {{ template.description }}
                </p>

                <!-- DELETE -->
                <button v-if="!template.used" type="button" @click.stop="$emit('delete', template)" class="absolute top-2 right-2
                 opacity-0 group-hover:opacity-100
                 text-gray-500 hover:text-gray-900
                 transition" aria-label="Eliminar plantilla">
                    <SvgIcon name="trash" class="w-5 h-5" />
                </button>

                <!-- OVERLAY USED -->
                <div v-if="template.used" class="absolute inset-0 flex items-center justify-center
                 bg-black/50 text-white rounded-lg
                 text-sm font-semibold pointer-events-none">
                    Este vehículo ya tiene este tipo
                </div>
            </div>

            <!-- AGREGAR NUEVO -->
            <button type="button" @click="$emit('add')" class="p-4 sm:p-6 w-full sm:w-48 md:w-56 rounded-lg
               border bg-green-50 cursor-pointer
               text-center hover:bg-green-100 transition">
                <h3 class="text-lg font-semibold mb-2">
                    + Agregar Mantención
                </h3>
                <p class="text-gray-600 text-sm">
                    Crea un nuevo tipo
                </p>
            </button>

        </div>

        <!-- PAGINACIÓN -->
        <div v-if="totalPages > 1" class="flex items-center gap-3 mt-4">
            <button type="button" @click="$emit('prev')" :disabled="currentPage === 1" class="disabled:opacity-40"
                aria-label="Página anterior">
                <SvgIcon name="chevron-left" class="w-6 h-6" />
            </button>

            <span class="text-sm text-gray-700">
                Página {{ currentPage }} de {{ totalPages }}
            </span>

            <button type="button" @click="$emit('next')" :disabled="currentPage === totalPages"
                class="disabled:opacity-40" aria-label="Página siguiente">
                <SvgIcon name="chevron-right" class="w-6 h-6" />
            </button>
        </div>
    </div>
</template>

<script>
import SvgIcon from '@/components/icons/SvgIcon.vue'

export default {
    name: 'StepTemplates',

    components: { SvgIcon },

    props: {
        templates: { type: Array, required: true },
        selectedTemplate: Object,
        currentPage: Number,
        totalPages: Number
    },

    emits: ['select', 'delete', 'add', 'prev', 'next']
}
</script>

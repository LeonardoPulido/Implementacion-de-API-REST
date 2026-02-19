<template>
  <VBtn
    :color="color"
    variant="flat"
    class="calc-btn"
    :disabled="disabled"
    @click="onClick"
  >
    {{ label }}
  </VBtn>
</template>

<script setup lang="ts">
type Props = {
  label: string
  value?: string
  color?: string
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  value: undefined,
  color: 'surface',
  disabled: false,
})

const emit = defineEmits<{
  (e: 'press', value: string): void
}>()

function onClick() {
  emit('press', props.value ?? props.label)
}
</script>

<style scoped>
.calc-btn {
  width: 100%;
  height: 56px;
  font-size: 18px;
}
</style>

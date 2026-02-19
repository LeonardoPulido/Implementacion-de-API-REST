<template>
  <div class="calc-grid">
    <CalculatorButton v-for="b in buttons" :key="b.key" :label="b.label" :value="b.value" :color="b.color" @press="onPress" />
  </div>
</template>

<script setup lang="ts">
type ButtonDef = {
  key: string
  label: string
  value: string
  color?: string
}

const emit = defineEmits<{
  (e: 'press', value: string): void
}>()

const buttons: ButtonDef[] = [
  { key: '7', label: '7', value: '7' },
  { key: '8', label: '8', value: '8' },
  { key: '9', label: '9', value: '9' },
  { key: '/', label: '/', value: '/' },

  { key: '4', label: '4', value: '4' },
  { key: '5', label: '5', value: '5' },
  { key: '6', label: '6', value: '6' },
  { key: '*', label: '*', value: '*' },

  { key: '1', label: '1', value: '1' },
  { key: '2', label: '2', value: '2' },
  { key: '3', label: '3', value: '3' },
  { key: '-', label: '-', value: '-' },

  { key: '0', label: '0', value: '0' },
  { key: 'DEL', label: 'DEL', value: 'DEL' },
  { key: '+', label: '+', value: '+' },
  { key: '=', label: '=', value: '=' },
]

function onPress(value: string) {
  emit('press', value)
}
</script>

<style scoped>
.calc-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}
</style>

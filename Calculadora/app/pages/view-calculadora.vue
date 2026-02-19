<template>
  <VContainer class="py-10" style="max-width: 420px">
    <VCard variant="elevated" class="pa-4">
      <div class="display">
        {{ display }}
      </div>

      <div class="mt-4">
        <CalculatorKeyboard @press="handlePress" />
      </div>
    </VCard>
  </VContainer>
</template>

<script setup lang="ts">
const display = ref('')

async function handlePress(value: string) {
  if (value === 'DEL') {
    display.value = display.value.slice(0, -1)
    return
  }

  if (value === '=') {
    const expression = display.value
    if (!expression.trim()) return

    try {
      const res = await $fetch<{ result: number }>('http://127.0.0.1:8000/api/calculate/', {
        method: 'POST',
        body: { expression },
      })
      display.value = String(res.result)
    } catch {
      display.value = 'Error'
    }
    return
  }

  display.value += value
}
</script>

<style scoped>
.display {
  width: 100%;
  min-height: 56px;
  padding: 12px;
  border-radius: 8px;
  background: rgba(0, 0, 0, 0.06);
  font-size: 22px;
  text-align: right;
  overflow: hidden;
}
</style>

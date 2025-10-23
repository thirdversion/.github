<script setup>
const props = defineProps({
  msg: {
    type: String,
    default: 'Hello Vue 3 + Vite'
  }
})
</script>

<template>
  <div>
    <h1>{{ props.msg }}</h1>
    <p>
      Edit <code>src/components/HelloWorld.vue</code> to get started.
    </p>
  </div>
</template>

<style scoped>
h1 {
  font-size: 2.5rem;
}

code {
  font-family: ui-monospace, SFMono-Regular, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace;
}
</style>

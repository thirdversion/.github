<script setup>
import HelloWorld from './components/HelloWorld.vue'
</script>

<template>
  <main class="container">
    <img alt="Vue logo" class="logo" src="https://vitejs.dev/logo.svg" width="125" height="125" />
    <HelloWorld msg="You did it!" />
  </main>
</template>

<style scoped>
.container {
  display: grid;
  place-items: center;
  min-height: 100vh;
  gap: 2rem;
  text-align: center;
}

.logo {
  animation: rotate 20s linear infinite;
}

@keyframes rotate {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>

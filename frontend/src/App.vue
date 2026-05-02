<template>
  <div id="app">
    <router-view />
    <GlobalLoading />
    <ToastContainer />
    <ConfirmDialog />
  </div>
</template>

<script setup>
import GlobalLoading from '@/components/GlobalLoading.vue'
import ToastContainer from '@/components/ToastContainer.vue'
import ConfirmDialog from '@/components/ConfirmDialog.vue'
</script>

<style>
html, body, #app {
  height: 100%;
}

body {
  margin: 0;
  padding: 0;
  background-color: #f8f9fa;
}
</style>

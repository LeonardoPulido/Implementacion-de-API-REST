// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },

  css: ['vuetify/styles', '@mdi/font/css/materialdesignicons.css'],

  // 1. El modulo se declara aqui
  modules: ['vuetify-nuxt-module'],

  // 2. El modulo proporciona esta clave 'vuetify'
  vuetify: {
   /**
    * Opciones del modulo
    * (aqui es donde le decimos que use los iconos MDI)
    */
   vuetifyOptions: {
     icons: {
       defaultSet: 'mdi', // Esto activa la importación automatica de @mdi/font
       sets: ['mdi'],
      },
     },
  },
})

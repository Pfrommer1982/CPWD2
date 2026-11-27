<script setup lang="ts">
const i18nHead = useLocaleHead()
const route = useRoute()

const showFooter = computed(() => !route.meta.hideFooter)

useHead(() => ({
  htmlAttrs: {
    lang: i18nHead.value.htmlAttrs?.lang ?? 'nl',
  },
}))

</script>

<template>
  <div class="layout">
    <SeoSiteSchema />
    <UiAppNav />
    <main class="layout__main">
      <slot />
    </main>
    <SectionsFinaleSection v-if="showFooter" />
    <GsapScrollProgress />
  </div>
</template>

<style lang="scss">
.layout {
  min-height: 100vh;
  background: $color-bg;
  color: $color-text;
}
</style>

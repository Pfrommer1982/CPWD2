<script setup lang="ts">
definePageMeta({ layout: 'default' })

const seo = useSectionTranslations('seo')

useSeo(computed(() => ({
  title: seo.t('home.title'),
  description: seo.t('home.description'),
})))
</script>

<template>
  <div class="home">
    <SectionsHeroSection />
    <SectionsWorkSection />
    <SectionsHomeConversionSection />
    <SectionsAboutSection />
    <SectionsServicesSection />
    <SectionsHomeAnswersSection />
  </div>
</template>

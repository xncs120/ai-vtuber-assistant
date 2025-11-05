<template>
  <div class="p-4 border-b border-base-300 flex justify-between items-center">
    <div class="flex items-center gap-2">
      <h2 class="text-lg font-semibold">Settings</h2>
    </div>

    <div class="flex justify-between items-center gap-4">
      <button @click="emit('update:isDrawerOpen', false)" class="text-xl cursor-pointer">
        <i class="fa fa-angle-double-left"></i>
      </button>
    </div>
  </div>

  <div class="pt-4 px-3 space-y-4">
    <select v-model="selectedAvatar" id="avatar" class="select w-full">
      <option disabled value="">Avatar</option>
      <option v-for="avatar in avatars" :key="avatar.name" :value="avatar.name">
        {{ avatar.name }}
      </option>
    </select>

    <PlaygroundSettings />

    <button
      class="btn btn-primary w-full"
      @click="toggleScreenCapture"
    >
      <i class="fa fa-desktop"></i> Toggle on/off screen capture streaming
    </button>
    
    <button
      class="btn btn-primary w-full"
      @click="toggleBackgroundUpload"
    >
      <i class="fa fa-image"></i> Toggle add/remove background image
    </button>
    <input
      type="file"
      ref="fileInput"
      class="hidden"
      @change="handleBackgroundUpload"
    />

    <button
      class="btn btn-primary w-full"
      @click="toggleSubtitle"
    >
      <i class="fa fa-cc"></i> Toggle on/off subtitle
    </button>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useStore } from 'vuex'
import PlaygroundSettings from './customs/PlaygroundSettings.vue'

const store = useStore()
const props = defineProps({
  isDrawerOpen: Boolean,
})

const avatars = computed(() => store.state.settings.avatar.list)
const selectedAvatar = computed({
  get: () => store.state.settings.avatar.selected,
  set: (value) => store.commit('settings/setSelectedAvatar', value)
})
const isScreenCapture = computed(() => store.state.settings.isScreenCapture)
const fileInput = ref(null)
const backgroundImage = computed(() => store.state.settings.backgroundImage)
const isSubtitleOn = computed({
  get: () => store.state.settings.isSubtitleOn,
  set: (value) => store.commit('settings/setIsSubtitleOn', value)
})

const emit = defineEmits(['update:isDrawerOpen'])

const toggleScreenCapture = () => {
  if (isScreenCapture.value) {
    store.commit('settings/setIsScreenCapture', false)
  } else {
    store.commit('settings/setIsScreenCapture', true)
  }
}

const toggleBackgroundUpload = () => {
  if (backgroundImage.value === '') {
    fileInput.value.click()
  } else {
    URL.revokeObjectURL(backgroundImage.value)
    store.commit('settings/setBackgroundImage', '')
  }
}

const handleBackgroundUpload = (event) => {
  const file = event.target.files[0]
  if (!file) return
  store.commit('settings/setBackgroundImage', URL.createObjectURL(file))
}

const toggleSubtitle = () => {
  if (isSubtitleOn.value) {
    store.commit('settings/setIsSubtitleOn', false)
  } else {
    store.commit('settings/setIsSubtitleOn', true)
  }
}
</script>
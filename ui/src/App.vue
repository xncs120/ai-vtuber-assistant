<template>
  <div class="flex h-screen overflow-hidden">
    <!-- initiate -->
    <div style="display: none;"><PlaygroundSettings /></div>

    <PushDrawer :isDrawerOpen="isSettingDrawerOpen">
      <template #menuTemplate>
        <Settings v-model:isDrawerOpen="isSettingDrawerOpen" />
      </template>
    </PushDrawer>
    
    <PushDrawer :isDrawerOpen="isChatDrawerOpen">
      <template #menuTemplate>
        <ChatRoom v-model:isDrawerOpen="isChatDrawerOpen" />
      </template>
    </PushDrawer>

    <div>
      <div
        class="fixed bottom-28 left-4 z-50 flex items-center"
        :title="!selectedAgent ? 'Select an agent from setting first' : 'Start/Stop microphone'"
      >
        <button
          @click="toggleMic"
          class="btn btn-primary w-10 h-10 rounded-full flex items-center justify-center"
          :disabled="inResponse || !selectedAgent"
        >
          <i :class="['fa fa-microphone', activeMic ? 'pulse-icon' : '']"></i>
        </button>

        <div
          v-if="activeMic"
          class="ml-3 bg-black text-white p-3 rounded-lg shadow-lg max-w-xs"
          style="white-space: pre-wrap;"
        >
          {{ transcript }}
        </div>
      </div>

      <button
        @click="isChatDrawerOpen = true"
        class="btn btn-primary w-10 rounded-full fixed bottom-16 left-4 z-50"
      >
        <i class="fa fa-comment"></i>
      </button>

      <button
        @click="isSettingDrawerOpen = true"
        class="btn btn-primary w-10 rounded-full fixed bottom-4 left-4 z-50"
      >
        <i class="fa fa-cog"></i>
      </button>

      <Live2DViewer />
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useStore } from 'vuex'
import PushDrawer from './components/customs/PushDrawer.vue'
import ChatRoom from './components/ChatRoom.vue'
import Live2DViewer from './components/Live2DViewer.vue'
import Settings from './components/Settings.vue'
import PlaygroundSettings from './components/customs/PlaygroundSettings.vue'

const store = useStore()

const isChatDrawerOpen = ref(false)
const isSettingDrawerOpen = ref(false)
const activeMic = ref(false)
const transcript = ref('')
let recognition = null
const selectedAgent = computed({
  get: () => store.state.playground.selectedAgent,
  set: (val) => store.commit('playground/setSelectedAgent', val),
})
const selectedSession = computed({
  get: () => store.state.playground.selectedSession,
  set: (val) => store.commit('playground/setSelectedSession', val),
})
const inResponse = computed(() => store.state.playground.inResponse)

const toggleMic = () => {
  activeMic.value = !activeMic.value

  if (!recognition) return

  if (activeMic.value) {
    recognition.start()
  } else {
    recognition.stop()
  }
}

const sendMessage = (message) => {
  if (message) {
    store.dispatch('playground/sendMessage', {
      agentId: selectedAgent.value,
      sessionId: selectedSession.value,
      message: "hello",
      fromMic: true,
    })
  }
}

if (window.SpeechRecognition || window.webkitSpeechRecognition) {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition
  recognition = new SpeechRecognition()
  recognition.lang = 'en-US'
  recognition.interimResults = true
  recognition.continuous = true

  recognition.onresult = (event) => {
    const text = Array.from(event.results)
      .map(result => result[0].transcript)
      .join('')
    transcript.value = text
  }

  recognition.onend = () => {
    if (activeMic.value) {
      recognition.start()
    } else {
      if (transcript.value !== '') {
        sendMessage(transcript.value)
        transcript.value = ''
      }
    }
  }
} else {
  alert('Speech recognition not supported in this browser.')
}
</script>

<style scoped>
.pulse-icon {
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0% {transform: scale(1); color: white;}
  50% {transform: scale(1.3); color: red;}
  100% {transform: scale(1); color: white;}
}
</style>
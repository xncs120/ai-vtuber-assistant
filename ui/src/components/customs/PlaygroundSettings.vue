<template>
  <select v-model="selectedAgent" id="agent" class="select w-full">
    <option disabled value="">Agent</option>
    <option v-for="agent in agents" :key="agent.id" :value="agent.id">
      {{ agent.id }}
    </option>
  </select>

  <div class="flex justify-between items-center">
    <select v-model="selectedSession" id="session" class="select w-full rounded-r-none border-r-0" :disabled="!selectedAgent">
      <option disabled value="">Session</option>
      <option v-for="session in sessions" :key="session.session_id" :value="session.session_id">
        {{ session.session_name }}
      </option>
    </select>
    <button
      class="btn bg-transparent border-base-300 shadow-none rounded-l-none"
      title="Delete selected session!"
      @click="deleteSelectedSession"
    >
      <i class="fa fa-times"></i>
    </button>
  </div>
</template>

<script setup>
import { computed, watch, onMounted } from 'vue'
import { useStore } from 'vuex'
import { useRouter, useRoute } from 'vue-router'

const store = useStore()
const router = useRouter()
const route = useRoute()
const queryString = window.location.search
const urlParams = new URLSearchParams(queryString)

const agents = computed(() => store.state.playground.agents)
const selectedAgent = computed({
  get: () => store.state.playground.selectedAgent,
  set: (val) => store.commit('playground/setSelectedAgent', val),
})
const sessions = computed(() => store.state.playground.sessions)
const selectedSession = computed({
  get: () => store.state.playground.selectedSession,
  set: (val) => store.commit('playground/setSelectedSession', val),
})
const messages = computed({
  get: () => store.state.playground.messages,
  set: (val) => store.commit('playground/setMessages', val),
})

const deleteSelectedSession = async () => {
  if (selectedSession.value) {
    const confirmed = window.confirm(`Are you sure you want to delete "${selectedSession.value}"?`)

    if (confirmed) {
      await store.dispatch('playground/deleteSession', selectedSession.value)
      selectedSession.value = ''
      messages.value = []
    }
  }
}

onMounted(() => {
  store.dispatch('playground/fetchAgents')

  selectedAgent.value = urlParams.get('agent') || ''

  setTimeout(() => {
    const exists = sessions.value.some(
      (session) => session.session_id === urlParams.get('session') || ''
    )
    if (exists) {
      selectedSession.value = urlParams.get('session') 
    }
  }, 1000)
})

watch(selectedAgent, (agentId) => {
  messages.value = []
  selectedSession.value = ''
  if (agentId) {
    router.push({ query: { ...route.query, agent: agentId, session: undefined } })
    store.dispatch('playground/fetchSessions', agentId)
  }
})

watch(selectedSession, (sessionId) => {
  if (sessionId) {
    router.push({ query: { ...route.query, session: sessionId } })
    store.dispatch('playground/fetchMessages', sessionId)
  }
})
</script>
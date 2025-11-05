import {
  getPlaygroundAgentsAPI,
  sendPlaygroundAgentMessageAPI,
  sendAgentMessageAPI2,
  getPlaygroundSessionsAPI,
  getPlaygroundSessionAPI,
  deletePlaygroundSessionAPI,
} from '../apis/playground'

export default {
  namespaced: true,

  state: () => ({
    agents: [],
    selectedAgent: '',
    sessions: [],
    selectedSession: '',
    messages: [],
    messageFromMic: '',
    voiceFromMic: '',
    inResponse: false,
  }),

  mutations: {
    setAgents(state, agents) {
      state.agents = agents
    },
    setSelectedAgent(state, agentId) {
      state.selectedAgent = agentId
    },
    setSessions(state, sessions) {
      state.sessions = sessions
    },
    setSelectedSession(state, sessionId) {
      state.selectedSession = sessionId
    },
    setMessages(state, messages) {
      state.messages = messages
    },
    setContentFromMic(state, {message, voiceBase64}) {
      state.messageFromMic = message
      state.voiceFromMic = voiceBase64
    },
    addMessage(state, message) {
      state.messages.push(message)
    },
    updateLastMessage(state, chunk) {
      const last = state.messages[state.messages.length - 1]
      if (last?.content) {
        if (last.content === '...') {
          last.content = chunk
        } else {
          last.content += chunk
        }
      }
    },
    updateLastMessageFromMic(state, chunk) {
      state.messages.pop()
      state.messages.push(chunk)
      state.messageFromMic = chunk.content
      state.voiceFromMic = chunk.audio_base64
    },
    changeInResponse(state, inResponse) {
      state.inResponse = inResponse
    },
    removeSession(state, sessionId) {
      state.sessions = state.sessions.filter(
        (session) => session.session_id !== sessionId
      )
    },
  },

  actions: {
    async fetchAgents({ commit }) {
      const results = await getPlaygroundAgentsAPI()
      commit('setAgents', results)
    },
    async fetchSessions({ commit }, agentId) {
      const results = await getPlaygroundSessionsAPI(agentId)
      commit('setSessions', results)
    },
    async fetchMessages({ commit }, sessionId) {
      const results = await getPlaygroundSessionAPI(sessionId)
      commit('setMessages', results ?? [])
    },
    async sendMessage({ commit }, { agentId, sessionId, message, fromMic = false }) {
      commit('changeInResponse', true)
      commit('addMessage', { role: 'user', content: message })
      commit('addMessage', { role: 'assistant', content: '...' })

      let response = null

      if (fromMic) {
        response = await sendAgentMessageAPI2(agentId, sessionId, message)
        commit('updateLastMessageFromMic', response)
      } else {
        response = await sendPlaygroundAgentMessageAPI(agentId, sessionId, message, (data) => {
          commit('updateLastMessage', data.content)
        })
      }

      if (response) {
        commit('changeInResponse', false)
      }

      if (sessionId === '') {
        const results = await getPlaygroundSessionsAPI(agentId)
        commit('setSessions', results)
        commit('setSelectedSession', results[0]?.session_id ?? '')
      }
    },
    async deleteSession({ commit }, sessionId) {
      const results = await deletePlaygroundSessionAPI(sessionId)
      commit('removeSession', results)
    },
  },

  getters: {
    getAgents: (state) => state.agents,
    getSelectedAgent: (state) => state.selectedAgent,
    getSessions: (state) => state.sessions,
    getSelectedSession: (state) => state.selectedSession,
    getMessages: (state) => state.messages,
  },
}

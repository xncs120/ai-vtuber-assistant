export default {
  namespaced: true,

  state: () => ({
    avatar: {
      selected: 'Mao',
      list: [{
        name: 'Mao',
        profile: '/models/mao/profile.png',
        model: '/models/mao/runtime/mao_pro.model3.json',
      },
      {
        name: 'Tamamo',
        profile: '/models/poblanc/320a8d56-277a-4bd3-9925-4cc098b78769.png',
        model: '/models/poblanc/Poblanc.model3.json',
      }]
    },
    isScreenCapture: false,
    backgroundImage: '',
    isSubtitleOn: false,
  }),

  mutations: {
    setSelectedAvatar(state, name) {
      state.avatar.selected = name
    },
    setIsScreenCapture(state, status) {
      state.isScreenCapture = status
    },
    setBackgroundImage(state, imagePath) {
      state.backgroundImage = imagePath
    },
    setIsSubtitleOn(state, status) {
      state.isSubtitleOn = status
    },
  },

  getters: {
    getSelectedAvatar: (state) => state.avatar,
    getIsScreenCapture: (state) => state.isScreenCapture,
    getBackgroundImage: (state) => state.backgroundImage,
    getIsSubtitleOn: (state) => state.isSubtitleOn,
  },
}

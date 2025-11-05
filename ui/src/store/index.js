import { createStore } from 'vuex'
import playground from './playground'
import settings from './settings'

const store = createStore({
  modules: {
    playground,
    settings,
  },
})

export default store
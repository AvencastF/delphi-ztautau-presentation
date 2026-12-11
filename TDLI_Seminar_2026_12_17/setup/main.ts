import { defineAppSetup } from '@slidev/types'
import { applyPalette } from './apply-palette.js'

export default defineAppSetup(() => {
  if (typeof document !== 'undefined') applyPalette()
})

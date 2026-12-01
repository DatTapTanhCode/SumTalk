import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource-variable/geist'
import '@fontsource-variable/geist-mono'
import '@fontsource-variable/handjet/full.css'
import { App } from './App'
import './index.css'
import { startAuth } from './lib/auth'
import { startServerWatch } from './lib/server'
import { startSync } from './offline/sync'

const sharedPage = window.location.pathname.startsWith('/share/')
if (!sharedPage) {
  startAuth()
  startServerWatch()
  startSync()
}

if (import.meta.env.PROD && !sharedPage && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => void navigator.serviceWorker.register('/sw.js').catch(() => undefined))
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)

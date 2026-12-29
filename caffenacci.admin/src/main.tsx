import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'
import ApiLimitNotice from './ApiLimitNotice'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <ApiLimitNotice /><App />
  </StrictMode>,
)

import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { LanguageProvider } from './contexts/LanguageContext'
import { SessionProvider } from './contexts/SessionContext'
import HomeScreen from './components/HomeScreen'
import './App.css'

function App() {
  return (
    <LanguageProvider>
      <SessionProvider>
        <Router>
          <Routes>
            <Route path="/" element={<HomeScreen />} />
          </Routes>
        </Router>
      </SessionProvider>
    </LanguageProvider>
  )
}

export default App

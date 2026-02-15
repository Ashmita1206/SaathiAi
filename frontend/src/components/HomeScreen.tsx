import { useLanguage } from '../contexts/LanguageContext'
import './HomeScreen.css'

function HomeScreen() {
  const { language, setLanguage } = useLanguage()

  const toggleLanguage = () => {
    setLanguage(language === 'hi' ? 'en' : 'hi')
  }

  const translations = {
    hi: {
      title: 'एआई सामुदायिक सहायक',
      tapToSpeak: 'बोलने के लिए दबाएं',
      typeQuestion: 'या अपना सवाल लिखें',
      quickHelp: 'त्वरित सहायता',
      schemes: 'योजनाएं',
      education: 'शिक्षा',
      jobs: 'नौकरियां',
      help: 'मदद'
    },
    en: {
      title: 'AI Community Assistant',
      tapToSpeak: 'Tap to Speak',
      typeQuestion: 'Or type your question',
      quickHelp: 'Quick Help',
      schemes: 'Schemes',
      education: 'Education',
      jobs: 'Jobs',
      help: 'Help'
    }
  }

  const t = translations[language]

  return (
    <div className="home-screen">
      <header className="header">
        <h1>{t.title}</h1>
        <button 
          className="language-toggle button"
          onClick={toggleLanguage}
          aria-label="Toggle language"
        >
          {language === 'hi' ? '🇮🇳 हिंदी | English 🇬🇧' : '🇬🇧 English | हिंदी 🇮🇳'}
        </button>
      </header>

      <main className="main-content">
        <div className="voice-section">
          <button 
            className="mic-button"
            aria-label={t.tapToSpeak}
          >
            🎤
          </button>
          <p className="tap-text">{t.tapToSpeak}</p>
        </div>

        <div className="text-input-section">
          <p>{t.typeQuestion}</p>
          <div className="input-group">
            <input 
              type="text" 
              className="text-input"
              placeholder={t.typeQuestion}
              aria-label="Type your question"
            />
            <button className="button send-button">Send</button>
          </div>
        </div>

        <div className="quick-help-section">
          <h2>{t.quickHelp}</h2>
          <div className="help-buttons">
            <button className="button help-button">
              📋 {t.schemes}
            </button>
            <button className="button help-button">
              📚 {t.education}
            </button>
            <button className="button help-button">
              💼 {t.jobs}
            </button>
            <button className="button help-button">
              ❓ {t.help}
            </button>
          </div>
        </div>
      </main>
    </div>
  )
}

export default HomeScreen

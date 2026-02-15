import { createContext, useContext, useState, useEffect, ReactNode } from 'react'

interface SessionContextType {
  sessionId: string
}

const SessionContext = createContext<SessionContextType | undefined>(undefined)

function generateSessionId(): string {
  return crypto.randomUUID()
}

export function SessionProvider({ children }: { children: ReactNode }) {
  const [sessionId] = useState<string>(() => {
    // Try to get existing session from localStorage
    const existing = localStorage.getItem('sessionId')
    if (existing) {
      return existing
    }
    // Generate new session
    const newId = generateSessionId()
    localStorage.setItem('sessionId', newId)
    return newId
  })

  useEffect(() => {
    // Store session ID
    localStorage.setItem('sessionId', sessionId)
  }, [sessionId])

  return (
    <SessionContext.Provider value={{ sessionId }}>
      {children}
    </SessionContext.Provider>
  )
}

export function useSession() {
  const context = useContext(SessionContext)
  if (context === undefined) {
    throw new Error('useSession must be used within a SessionProvider')
  }
  return context
}

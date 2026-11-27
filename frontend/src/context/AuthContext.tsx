import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import type { ReactNode } from 'react'
import { api, clearSession, getToken, post, setSession } from '../lib/api'
import type { AuthResponse, User } from '../lib/api'

type AuthContextValue = {
  user: User | null; loading: boolean
  login: (email: string, password: string) => Promise<void>
  register: (displayName: string, email: string, password: string) => Promise<void>
  logout: () => Promise<void>
}
const AuthContext = createContext<AuthContextValue | null>(null)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(() => {
    if (!getToken()) return null
    const saved = localStorage.getItem('backendatlas.user')
    try { return saved ? JSON.parse(saved) as User : null } catch { return null }
  })
  const [loading, setLoading] = useState(Boolean(getToken()))

  useEffect(() => {
    const handleUnauthorized = () => setUser(null)
    window.addEventListener('backendatlas:unauthorized', handleUnauthorized)
    if (!getToken()) { setLoading(false); return () => window.removeEventListener('backendatlas:unauthorized', handleUnauthorized) }
    api<User>('/auth/me').then(setUser).catch(() => {
      // Keep the cached identity during a temporary network/server outage.
      // A real 401 clears the session through the shared API unauthorized event.
      if (!getToken()) setUser(null)
    }).finally(() => setLoading(false))
    return () => window.removeEventListener('backendatlas:unauthorized', handleUnauthorized)
  }, [])

  const accept = (auth: AuthResponse) => { setSession(auth); setUser(auth.user) }
  const login = async (email: string, password: string) => accept(await post<AuthResponse>('/auth/login', { email, password }))
  const register = async (displayName: string, email: string, password: string) => accept(await post<AuthResponse>('/auth/register', { displayName, email, password }))

  const logout = async () => {
    try {
      if (getToken()) await post<void>('/auth/logout')
    } catch {
      // Always clear this browser's credentials. If the network is unavailable,
      // server-side revocation cannot be confirmed and the access token expires normally.
    } finally {
      clearSession()
      setUser(null)
    }
  }

  const value = useMemo(() => ({ user, loading, login, register, logout }), [user, loading])
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
export function useAuth() {
  const value = useContext(AuthContext)
  if (!value) throw new Error('useAuth must be used inside AuthProvider')
  return value
}

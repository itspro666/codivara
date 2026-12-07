import { createContext, useContext, useEffect, useMemo, useRef, useState } from 'react'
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
  const authRequestVersion = useRef(0)
  const mounted = useRef(false)

  useEffect(() => {
    mounted.current = true
    const handleUnauthorized = () => {
      authRequestVersion.current++
      if (mounted.current) setUser(null)
    }
    window.addEventListener('backendatlas:unauthorized', handleUnauthorized)
    if (!getToken()) {
      setLoading(false)
      return () => {
        mounted.current = false
        window.removeEventListener('backendatlas:unauthorized', handleUnauthorized)
      }
    }

    const version = authRequestVersion.current
    api<User>('/auth/me').then((currentUser) => {
      if (mounted.current && authRequestVersion.current === version && getToken()) setUser(currentUser)
    }).catch(() => {
      // Keep the cached identity during a temporary network/server outage.
      // A real 401 clears the session through the shared API unauthorized event.
      if (mounted.current && authRequestVersion.current === version && !getToken()) setUser(null)
    }).finally(() => {
      if (mounted.current && authRequestVersion.current === version) setLoading(false)
    })
    return () => {
      mounted.current = false
      window.removeEventListener('backendatlas:unauthorized', handleUnauthorized)
    }
  }, [])

  const accept = (auth: AuthResponse) => {
    authRequestVersion.current++
    setSession(auth)
    setUser(auth.user)
    setLoading(false)
  }
  const login = async (email: string, password: string) => {
    const version = ++authRequestVersion.current
    const auth = await post<AuthResponse>('/auth/login', { email, password })
    if (authRequestVersion.current === version && mounted.current) accept(auth)
  }
  const register = async (displayName: string, email: string, password: string) => {
    const version = ++authRequestVersion.current
    const auth = await post<AuthResponse>('/auth/register', { displayName, email, password })
    if (authRequestVersion.current === version && mounted.current) accept(auth)
  }

  const logout = async () => {
    const version = ++authRequestVersion.current
    try {
      if (getToken()) await post<void>('/auth/logout')
    } catch {
      // Always clear this browser's credentials unless a newer login has replaced this session.
      // If the network is unavailable, server-side revocation cannot be confirmed and the
      // access token expires normally.
    } finally {
      // A login/register started while logout was pending owns the newer session.
      // Do not let this older logout response erase it.
      if (authRequestVersion.current === version) {
        authRequestVersion.current++
        clearSession()
        setUser(null)
        setLoading(false)
      }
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

import React from 'react'

type Props = { children: React.ReactNode }
type State = { failed: boolean }

/** Prevents an unexpected rendering exception from leaving a blank application shell. */
export default class AppErrorBoundary extends React.Component<Props, State> {
  state: State = { failed: false }

  static getDerivedStateFromError(): State {
    return { failed: true }
  }

  componentDidCatch(error: Error, info: React.ErrorInfo) {
    console.error('Codivara UI rendering error:', error, info.componentStack)
  }

  render() {
    if (this.state.failed) {
      return (
        <main className="fatal-error-screen">
          <div className="fatal-error-card">
            <span className="section-eyebrow">WORKSPACE RECOVERY</span>
            <h1>This page ran into an unexpected problem.</h1>
            <p>Your saved learning data remains on the server. Reload the workspace to try again.</p>
            <button className="button button-primary" onClick={() => window.location.reload()}>Reload Codivara</button>
          </div>
        </main>
      )
    }
    return this.props.children
  }
}

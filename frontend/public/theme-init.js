(() => {
  try {
    if (window.localStorage.getItem('backendatlas.theme') === 'dark') {
      document.documentElement.dataset.theme = 'dark'
    }
  } catch {
    // Storage may be unavailable in locked-down browser contexts.
  }
})()

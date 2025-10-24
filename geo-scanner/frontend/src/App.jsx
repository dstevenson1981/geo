/**
 * Main App Component with React Router
 * Handles routing, global state, and error boundaries
 */
import { BrowserRouter as Router, Routes, Route, Navigate, useParams } from 'react-router-dom'
import { ScanProvider } from './context/ScanContext'
import ErrorBoundary from './components/ErrorBoundary'
import { ToastContainer } from './components/Toast'
import LandingPage from './components/LandingPage'
import OnboardingFlow from './components/OnboardingFlow'
import ProcessingScreen from './components/ProcessingScreen'

// Wrapper component to extract scanId from URL params
function ProcessingScreenWrapper() {
  const { scanId } = useParams()
  return <ProcessingScreen scanId={scanId} onReset={() => window.location.href = '/'} />
}

function App() {
  return (
    <ErrorBoundary>
      <ScanProvider>
        <Router>
          <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-blue-50">
            <Routes>
              {/* Landing Page */}
              <Route path="/" element={<LandingPage />} />
              
              {/* Onboarding Flow */}
              <Route path="/onboarding" element={<OnboardingFlow />} />
              
              {/* Processing Screen with scan ID */}
              <Route path="/processing/:scanId" element={<ProcessingScreenWrapper />} />
              
              {/* Catch all - redirect to home */}
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
            
            {/* Global Toast Notifications */}
            <ToastContainer />
          </div>
        </Router>
      </ScanProvider>
    </ErrorBoundary>
  )
}

export default App

import { useEffect, useState } from 'react'
import { Loader2, CheckCircle2, XCircle, TrendingUp, AlertCircle, Home } from 'lucide-react'
import axios from 'axios'

// Configure axios base URL
axios.defaults.baseURL = 'http://localhost:8000'

export default function ProcessingScreen({ scanId, onReset }) {
  const [status, setStatus] = useState('pending')
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)
  const [currentStep, setCurrentStep] = useState(1)

  const steps = [
    { id: 1, name: 'Technical Scan', desc: 'Analyzing website infrastructure' },
    { id: 2, name: 'AI Testing', desc: 'Querying ChatGPT, Claude & Perplexity' },
    { id: 3, name: 'Analysis', desc: 'Parsing responses and scoring visibility' },
    { id: 4, name: 'Report Generation', desc: 'Compiling comprehensive results' }
  ]

  useEffect(() => {
    if (!scanId) return

    const checkStatus = async () => {
      try {
        const response = await axios.get(`/api/scan/${scanId}`)
        const data = response.data

        setStatus(data.status)

        // Update step based on status
        if (data.status === 'processing' || data.status === 'analyzing_website' || data.status === 'generating_description' || data.status === 'finding_competitors' || data.status === 'generating_prompts' || data.status === 'testing_ai_models' || data.status === 'analyzing_responses' || data.status === 'generating_report') {
          if (data.technical_score) setCurrentStep(2)
          if (data.chatgpt_response) setCurrentStep(3)
          if (data.visibility_score) setCurrentStep(4)
        } else if (data.status === 'complete' || data.status === 'completed') {
          setCurrentStep(5)
          // Fetch full results when scan is complete
          try {
            const resultsResponse = await axios.get(`/api/scan/${scanId}/results`)
            setResults(resultsResponse.data)
          } catch (resultsErr) {
            console.error('Failed to fetch results:', resultsErr)
            // Still show completion even if results fail
            setResults(data)
          }
        } else if (data.status === 'failed') {
          setError('Scan failed. Please try again.')
        }
      } catch (err) {
        setError('Failed to fetch scan status')
      }
    }

    // Poll every 3 seconds
    const interval = setInterval(checkStatus, 3000)
    checkStatus() // Initial check

    return () => clearInterval(interval)
  }, [scanId])

  return (
    <div className="min-h-screen flex items-center justify-center px-4 py-12">
      <div className="max-w-3xl w-full">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          {/* Header */}
          <div className="text-center mb-8">
            {(status === 'completed' || status === 'complete') ? (
              <div className="inline-flex items-center justify-center w-16 h-16 bg-green-100 rounded-full mb-4">
                <CheckCircle2 className="w-8 h-8 text-green-600" />
              </div>
            ) : error ? (
              <div className="inline-flex items-center justify-center w-16 h-16 bg-red-100 rounded-full mb-4">
                <XCircle className="w-8 h-8 text-red-600" />
              </div>
            ) : (
              <div className="inline-flex items-center justify-center w-16 h-16 bg-purple-100 rounded-full mb-4">
                <Loader2 className="w-8 h-8 text-purple-600 animate-spin" />
              </div>
            )}

            <h2 className="text-3xl font-bold text-gray-900 mb-2">
              {(status === 'completed' || status === 'complete') ? 'Scan Complete!' : error ? 'Scan Failed' : 'Scanning Your Brand...'}
            </h2>
            <p className="text-gray-600">
              {(status === 'completed' || status === 'complete')
                ? 'Your GEO visibility report is ready' 
                : error 
                ? error 
                : 'This usually takes 2-3 minutes'}
            </p>
          </div>

          {/* Progress Steps */}
          {status !== 'completed' && status !== 'complete' && !error && (
            <div className="space-y-4 mb-8">
              {steps.map((step) => (
                <div key={step.id} className="flex items-center gap-4">
                  <div className={`flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center ${
                    step.id < currentStep ? 'bg-green-100 text-green-600' :
                    step.id === currentStep ? 'bg-purple-100 text-purple-600' :
                    'bg-gray-100 text-gray-400'
                  }`}>
                    {step.id < currentStep ? (
                      <CheckCircle2 className="w-5 h-5" />
                    ) : step.id === currentStep ? (
                      <Loader2 className="w-5 h-5 animate-spin" />
                    ) : (
                      <span className="text-sm font-medium">{step.id}</span>
                    )}
                  </div>
                  <div className="flex-1">
                    <p className="font-medium text-gray-900">{step.name}</p>
                    <p className="text-sm text-gray-500">{step.desc}</p>
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Results */}
          {(status === 'completed' || status === 'complete') && results && (
            <div className="space-y-6">
              {/* Scores */}
              <div className="grid md:grid-cols-2 gap-4">
                {/* AI Visibility Score */}
                <div className="bg-gradient-to-br from-purple-50 to-purple-100 p-6 rounded-xl">
                  <div className="flex items-center justify-between mb-2">
                    <h3 className="font-semibold text-gray-900">AI Visibility</h3>
                    <TrendingUp className="w-5 h-5 text-purple-600" />
                  </div>
                  <div className="text-4xl font-bold text-purple-600 mb-2">
                    {results.visibility_score || results.results?.visibility_score || 0}
                    <span className="text-lg text-purple-400">/100</span>
                  </div>
                  <p className="text-sm text-gray-600">
                    {results.visibility_score || results.results?.visibility_score ? 
                      (results.visibility_score || results.results?.visibility_score) > 70 ? '🟢 Excellent visibility' :
                      (results.visibility_score || results.results?.visibility_score) > 40 ? '🟡 Moderate visibility' :
                      '🔴 Low visibility' : '📊 Analysis in progress...'}
                  </p>
                </div>

                {/* Technical Score */}
                <div className="bg-gradient-to-br from-blue-50 to-blue-100 p-6 rounded-xl">
                  <div className="flex items-center justify-between mb-2">
                    <h3 className="font-semibold text-gray-900">Technical SEO</h3>
                    <AlertCircle className="w-5 h-5 text-blue-600" />
                  </div>
                  <div className="text-4xl font-bold text-blue-600 mb-2">
                    {results.technical_score || results.results?.technical_scan?.overall_score || 0}
                    <span className="text-lg text-blue-400">/100</span>
                  </div>
                  <p className="text-sm text-gray-600">
                    {results.technical_score || results.results?.technical_scan?.overall_score ? 
                      (results.technical_score || results.results?.technical_scan?.overall_score) > 70 ? '🟢 Well optimized' :
                      (results.technical_score || results.results?.technical_scan?.overall_score) > 40 ? '🟡 Needs improvement' :
                      '🔴 Critical issues' : '📊 Analysis in progress...'}
                  </p>
                </div>
              </div>

              {/* AI Mentions */}
              <div className="bg-gray-50 p-6 rounded-xl">
                <h3 className="font-semibold text-gray-900 mb-4">AI Model Coverage</h3>
                <div className="space-y-3">
                  {['ChatGPT', 'Claude', 'Perplexity'].map((model) => {
                    const mentioned = results.mentioned_in?.includes(model.toLowerCase()) || 
                                    results.results?.mentioned_in?.includes(model.toLowerCase())
                    return (
                      <div key={model} className="flex items-center justify-between">
                        <span className="text-gray-700">{model}</span>
                        <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                          mentioned 
                            ? 'bg-green-100 text-green-700' 
                            : 'bg-gray-100 text-gray-700'
                        }`}>
                          {mentioned ? '✓ Mentioned' : '📊 Analysis pending'}
                        </span>
                      </div>
                    )
                  })}
                </div>
              </div>

              {/* Position */}
              {results.position && (
                <div className="bg-yellow-50 border border-yellow-200 p-4 rounded-lg">
                  <p className="text-sm text-yellow-800">
                    <strong>Ranking Position:</strong> #{results.position} when mentioned in AI responses
                  </p>
                </div>
              )}

              {/* Actions */}
              <button
                onClick={onReset}
                className="w-full px-6 py-3 bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-lg hover:shadow-lg transition inline-flex items-center justify-center gap-2"
              >
                <Home className="w-4 h-4" />
                Back to Home
              </button>
            </div>
          )}

          {/* Error State */}
          {error && (
            <div className="text-center">
              <button
                onClick={onReset}
                className="px-6 py-3 bg-gray-600 text-white rounded-lg hover:bg-gray-700 transition"
              >
                Try Again
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}


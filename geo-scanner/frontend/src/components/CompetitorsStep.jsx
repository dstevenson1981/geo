import { useState } from 'react'
import { Users, Sparkles, X, Loader2, Play } from 'lucide-react'
import axios from 'axios'

// Configure axios base URL
axios.defaults.baseURL = 'http://localhost:8000'

export default function CompetitorsStep({ data, updateData, onScanCreated, onBack }) {
  const [competitors, setCompetitors] = useState(data.competitors || [])
  const [loading, setLoading] = useState(false)
  const [scanning, setScanning] = useState(false)
  const [error, setError] = useState('')
  const [newName, setNewName] = useState('')
  const [newUrl, setNewUrl] = useState('')

  const handleFindCompetitors = async () => {
    setLoading(true)
    setError('')
    
    try {
      const response = await axios.post('/api/find-competitors', {
        description: data.description
      })
      // Cap to 6 competitors
      setCompetitors((response.data.competitors || []).slice(0, 6))
    } catch (err) {
      setError('Failed to find competitors. You can add them manually or skip.')
    } finally {
      setLoading(false)
    }
  }

  const removeCompetitor = (index) => {
    setCompetitors(competitors.filter((_, i) => i !== index))
  }

  const addCompetitor = () => {
    setError('')
    const name = newName.trim()
    const url = newUrl.trim()
    if (!name || !url) {
      setError('Please provide both name and URL')
      return
    }
    if (competitors.length >= 6) {
      setError('You can add up to 6 competitors')
      return
    }
    // Basic duplicate check
    const exists = competitors.some((c) => c.name.toLowerCase() === name.toLowerCase() || (c.url && c.url.toLowerCase() === url.toLowerCase()))
    if (exists) {
      setError('This competitor is already added')
      return
    }
    // Basic URL normalization
    const normalizedUrl = url.startsWith('http://') || url.startsWith('https://') ? url : `https://${url}`
    setCompetitors([...competitors, { name, url: normalizedUrl }])
    setNewName('')
    setNewUrl('')
  }

  const handleStartScan = async () => {
    setScanning(true)
    setError('')
    
    try {
      const response = await axios.post('/api/scan/init', {
        company_name: data.brandName,
        website_url: data.websiteUrl,
        email: data.email,
        description: data.description,
        competitors: competitors.map(comp => comp.name || comp)
      })
      
      updateData({ competitors })
      onScanCreated(response.data.scan_id)
    } catch (err) {
      console.error('Scan initiation error:', err)
      setError('Failed to start scan. Please try again.')
      setScanning(false)
    }
  }

  return (
    <div>
      <h2 className="text-3xl font-bold text-gray-900 mb-2">Who are your competitors?</h2>
      <p className="text-gray-600 mb-8">This helps us benchmark your AI visibility</p>

      <div className="space-y-6">
        {/* AI Find Button */}
        <button
          onClick={handleFindCompetitors}
          disabled={loading || competitors.length >= 6}
          className="w-full px-4 py-3 border-2 border-purple-200 text-purple-700 rounded-lg hover:border-purple-400 hover:bg-purple-50 transition inline-flex items-center justify-center gap-2 font-medium disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? (
            <>
              <Loader2 className="w-4 h-4 animate-spin" />
              Finding competitors...
            </>
          ) : (
            <>
              <Sparkles className="w-4 h-4" />
              {competitors.length >= 6 ? 'Limit reached (6)' : 'Find Competitors with AI'}
            </>
          )}
        </button>

        {/* Competitors List */}
        {competitors.length > 0 && (
          <div className="space-y-3">
            <label className="block text-sm font-medium text-gray-700">
              <div className="flex items-center gap-2">
                <Users className="w-4 h-4" />
                Competitors ({competitors.length})
              </div>
            </label>
            
            {competitors.map((comp, index) => (
              <div key={index} className="flex items-center justify-between bg-gray-50 px-4 py-3 rounded-lg">
                <div>
                  <p className="font-medium text-gray-900">{comp.name}</p>
                  {comp.url && <p className="text-sm text-gray-500">{comp.url}</p>}
                </div>
                <button
                  onClick={() => removeCompetitor(index)}
                  className="p-2 text-gray-400 hover:text-red-500 transition"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>
            ))}
          </div>
        )}

        {/* Add Competitor Manually */}
        <div className="space-y-3">
          <label className="block text-sm font-medium text-gray-700">Add competitor (max 6)</label>
          <div className="flex flex-col md:flex-row gap-3">
            <input
              value={newName}
              onChange={(e) => setNewName(e.target.value)}
              placeholder="Company name"
              className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
            />
            <input
              value={newUrl}
              onChange={(e) => setNewUrl(e.target.value)}
              placeholder="https://company.com"
              className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
            />
            <button
              onClick={addCompetitor}
              disabled={competitors.length >= 6}
              className="px-5 py-3 bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-lg hover:shadow-lg transition disabled:opacity-50"
            >
              Add
            </button>
          </div>
          <p className="text-xs text-gray-500">Tip: Include direct competitors your customers compare you with.</p>
        </div>

        {error && (
          <div className="bg-red-50 text-red-700 px-4 py-3 rounded-lg text-sm">
            {error}
          </div>
        )}

        {/* Info Box */}
        <div className="bg-blue-50 text-blue-700 px-4 py-3 rounded-lg text-sm">
          <p className="font-medium mb-1">What happens next?</p>
          <ul className="list-disc list-inside space-y-1 text-xs">
            <li>Technical SEO scan of your website</li>
            <li>Test your visibility in ChatGPT, Claude & Perplexity</li>
            <li>Compare against competitors</li>
            <li>Generate comprehensive GEO report</li>
          </ul>
          <p className="mt-2 text-xs">⏱️ Takes 2-3 minutes to complete</p>
        </div>

        {/* Buttons */}
        <div className="flex gap-4 pt-4">
          <button
            onClick={onBack}
            disabled={scanning}
            className="flex-1 px-6 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 transition disabled:opacity-50"
          >
            Back
          </button>
          <button
            onClick={handleStartScan}
            disabled={scanning}
            className="flex-1 px-6 py-3 bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-lg hover:shadow-lg transition inline-flex items-center justify-center gap-2 disabled:opacity-50"
          >
            {scanning ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                Starting Scan...
              </>
            ) : (
              <>
                <Play className="w-4 h-4" />
                Start GEO Scan
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  )
}


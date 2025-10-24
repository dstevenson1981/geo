import { useState } from 'react'
import { FileText, Sparkles, ArrowRight, Loader2 } from 'lucide-react'
import axios from 'axios'

// Configure axios base URL
axios.defaults.baseURL =http://localhost:8000'

export default function DescriptionStep({ data, updateData, onNext, onBack }) {
  const [description, setDescription] = useState(data.description || '')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleGenerateAI = async () => {
    setLoading(true)
    setError('')
    
    console.log('Generating AI description with data:', data)
    
    try {
      const response = await axios.post('/api/generate-description', {
        brand_name: data.brandName,
        website_url: data.websiteUrl,
        industry_hints: ''
      })
      console.log('AI generation response:', response.data)
      setDescription(response.data.description)
    } catch (err) {
      console.error('AI generation error:', err)
      setError('Failed to generate description. Please write one manually.')
    } finally {
      setLoading(false)
    }
  }

  const handleNext = () => {
    if (!description.trim()) {
      setError('Please provide a description')
      return
    }
    updateData({ description })
    onNext()
  }

  return (
    <div>
      <h2 className="text-3xl font-bold text-gray-900 mb-2">Describe your business</h2>
      <p className="text-gray-600 mb-8">Help us understand what you do (or let AI do it for you)</p>

      <div className="space-y-6">
        {/* AI Generate Button */}
        <button
          onClick={handleGenerateAI}
          disabled={loading}
          className="w-full px-4 py-3 border-2 border-purple-200 text-purple-700 rounded-lg hover:border-purple-400 hover:bg-purple-50 transition inline-flex items-center justify-center gap-2 font-medium"
        >
          {loading ? (
            <>
              <Loader2 className="w-4 h-4 animate-spin" />
              Generating with AI...
            </>
          ) : (
            <>
              <Sparkles className="w-4 h-4" />
              Generate with AI
            </>
          )}
        </button>

        {/* Description Textarea */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            <div className="flex items-center gap-2">
              <FileText className="w-4 h-4" />
              Business Description
            </div>
          </label>
          <textarea
            value={description}
            onChange={(e) => {
              setDescription(e.target.value)
              setError('')
            }}
            rows={6}
            placeholder="Describe what your company does, who you serve, and what makes you unique..."
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition resize-none"
          />
          <p className="text-sm text-gray-500 mt-2">
            2-3 sentences work best. This helps AI understand your business context.
          </p>
        </div>

        {error && (
          <div className="bg-red-50 text-red-700 px-4 py-3 rounded-lg text-sm">
            {error}
          </div>
        )}

        {/* Buttons */}
        <div className="flex gap-4 pt-4">
          <button
            onClick={onBack}
            className="flex-1 px-6 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 transition"
          >
            Back
          </button>
          <button
            onClick={handleNext}
            className="flex-1 px-6 py-3 bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-lg hover:shadow-lg transition inline-flex items-center justify-center gap-2"
          >
            Next
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  )
}


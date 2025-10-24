import { useState } from 'react'
import { Building2, Globe, ArrowRight } from 'lucide-react'

export default function BrandStep({ data, updateData, onNext, onBack }) {
  const [brandName, setBrandName] = useState(data.brandName || '')
  const [websiteUrl, setWebsiteUrl] = useState(data.websiteUrl || '')
  const [contactName, setContactName] = useState(data.contactName || '')
  const [email, setEmail] = useState(data.email || '')
  const [industry, setIndustry] = useState(data.industry || '')
  const [error, setError] = useState('')

  const handleNext = () => {
    if (!brandName.trim()) {
      setError('Please enter your brand name')
      return
    }
    if (!websiteUrl.trim()) {
      setError('Please enter your website URL')
      return
    }
    if (!contactName.trim()) {
      setError('Please enter your contact name')
      return
    }
    if (!email.trim()) {
      setError('Please enter your email')
      return
    }
    
    // Basic URL validation
    try {
      new URL(websiteUrl.startsWith('http') ? websiteUrl : `https://${websiteUrl}`)
    } catch {
      setError('Please enter a valid URL')
      return
    }

    // Basic email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    if (!emailRegex.test(email)) {
      setError('Please enter a valid email address')
      return
    }

    updateData({ brandName, websiteUrl, contactName, email, industry })
    onNext()
  }

  return (
    <div>
      <h2 className="text-3xl font-bold text-gray-900 mb-2">Tell us about your brand</h2>
      <p className="text-gray-600 mb-8">We'll use this to scan your AI visibility</p>

      <div className="space-y-6">
        {/* Brand Name */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            <div className="flex items-center gap-2">
              <Building2 className="w-4 h-4" />
              Brand Name
            </div>
          </label>
          <input
            type="text"
            value={brandName}
            onChange={(e) => {
              setBrandName(e.target.value)
              setError('')
            }}
            placeholder="e.g., Acme Corp"
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
          />
        </div>

        {/* Website URL */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            <div className="flex items-center gap-2">
              <Globe className="w-4 h-4" />
              Website URL
            </div>
          </label>
          <input
            type="url"
            value={websiteUrl}
            onChange={(e) => {
              setWebsiteUrl(e.target.value)
              setError('')
            }}
            placeholder="e.g., https://example.com"
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
          />
        </div>

        {/* Contact Name */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            <div className="flex items-center gap-2">
              <Building2 className="w-4 h-4" />
              Your Name
            </div>
          </label>
          <input
            type="text"
            value={contactName}
            onChange={(e) => {
              setContactName(e.target.value)
              setError('')
            }}
            placeholder="e.g., John Smith"
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
          />
        </div>

        {/* Email */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            <div className="flex items-center gap-2">
              <Globe className="w-4 h-4" />
              Email Address
            </div>
          </label>
          <input
            type="email"
            value={email}
            onChange={(e) => {
              setEmail(e.target.value)
              setError('')
            }}
            placeholder="e.g., john@example.com"
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
          />
        </div>

        {/* Industry */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            <div className="flex items-center gap-2">
              <Building2 className="w-4 h-4" />
              Industry (Optional)
            </div>
          </label>
          <input
            type="text"
            value={industry}
            onChange={(e) => {
              setIndustry(e.target.value)
              setError('')
            }}
            placeholder="e.g., Technology, Healthcare, Finance"
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
          />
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




import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import BrandStep from './BrandStep'
import DescriptionStep from './DescriptionStep'
import CompetitorsStep from './CompetitorsStep'

export default function OnboardingFlow() {
  const navigate = useNavigate()
  const [step, setStep] = useState(1)
  const [data, setData] = useState({
    brandName: '',
    websiteUrl: '',
    contactName: '',
    email: '',
    industry: '',
    description: '',
    competitors: []
  })

  const updateData = (updates) => {
    setData({ ...data, ...updates })
  }

  const nextStep = () => setStep(step + 1)
  const prevStep = () => {
    if (step === 1) {
      navigate('/')
    } else {
      setStep(step - 1)
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center px-4 py-12">
      <div className="max-w-2xl w-full">
        {/* Progress Bar */}
        <div className="mb-8">
          <div className="flex justify-between mb-2">
            <span className="text-sm font-medium text-gray-600">Step {step} of 3</span>
            <span className="text-sm font-medium text-gray-600">{Math.round((step / 3) * 100)}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div 
              className="bg-gradient-to-r from-purple-600 to-blue-600 h-2 rounded-full transition-all duration-300"
              style={{ width: `${(step / 3) * 100}%` }}
            ></div>
          </div>
        </div>

        {/* Step Content */}
        <div className="bg-white rounded-2xl shadow-xl p-8">
          {step === 1 && (
            <BrandStep 
              data={data} 
              updateData={updateData} 
              onNext={nextStep}
              onBack={prevStep}
            />
          )}
          {step === 2 && (
            <DescriptionStep 
              data={data} 
              updateData={updateData} 
              onNext={nextStep}
              onBack={prevStep}
            />
          )}
          {step === 3 && (
            <CompetitorsStep 
              data={data} 
              updateData={updateData} 
              onScanCreated={(scanId) => navigate(`/processing/${scanId}`)}
              onBack={prevStep}
            />
          )}
        </div>
      </div>
    </div>
  )
}



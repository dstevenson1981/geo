/**
 * Scan Context - Global state management for scan data
 * Provides scan ID, user info, and scan progress across components
 */
import { createContext, useContext, useState } from 'react'

const ScanContext = createContext()

export const useScan = () => {
  const context = useContext(ScanContext)
  if (!context) {
    throw new Error('useScan must be used within a ScanProvider')
  }
  return context
}

export const ScanProvider = ({ children }) => {
  const [scanId, setScanId] = useState(null)
  const [email, setEmail] = useState('')
  const [companyName, setCompanyName] = useState('')
  const [firstName, setFirstName] = useState('')
  const [lastName, setLastName] = useState('')
  const [websiteUrl, setWebsiteUrl] = useState('')
  const [description, setDescription] = useState('')
  const [competitors, setCompetitors] = useState([])
  const [progress, setProgress] = useState(0)
  const [currentStep, setCurrentStep] = useState('')
  const [status, setStatus] = useState('pending')

  const updateScanData = (data) => {
    if (data.scanId) setScanId(data.scanId)
    if (data.email) setEmail(data.email)
    if (data.companyName) setCompanyName(data.companyName)
    if (data.firstName) setFirstName(data.firstName)
    if (data.lastName) setLastName(data.lastName)
    if (data.websiteUrl) setWebsiteUrl(data.websiteUrl)
    if (data.description) setDescription(data.description)
    if (data.competitors) setCompetitors(data.competitors)
    if (data.progress !== undefined) setProgress(data.progress)
    if (data.currentStep) setCurrentStep(data.currentStep)
    if (data.status) setStatus(data.status)
  }

  const resetScan = () => {
    setScanId(null)
    setEmail('')
    setCompanyName('')
    setFirstName('')
    setLastName('')
    setWebsiteUrl('')
    setDescription('')
    setCompetitors([])
    setProgress(0)
    setCurrentStep('')
    setStatus('pending')
  }

  const value = {
    // State
    scanId,
    email,
    companyName,
    firstName,
    lastName,
    websiteUrl,
    description,
    competitors,
    progress,
    currentStep,
    status,
    
    // Setters
    setScanId,
    setEmail,
    setCompanyName,
    setFirstName,
    setLastName,
    setWebsiteUrl,
    setDescription,
    setCompetitors,
    setProgress,
    setCurrentStep,
    setStatus,
    
    // Utility functions
    updateScanData,
    resetScan,
  }

  return <ScanContext.Provider value={value}>{children}</ScanContext.Provider>
}

export default ScanContext



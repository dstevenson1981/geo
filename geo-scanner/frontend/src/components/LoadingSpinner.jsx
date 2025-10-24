/**
 * Loading Spinner Component
 * Reusable loading indicator with customizable size and color
 */
import { Loader2 } from 'lucide-react'

export default function LoadingSpinner({ size = 'md', color = 'purple', className = '', text = '' }) {
  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-8 h-8',
    lg: 'w-12 h-12',
    xl: 'w-16 h-16',
  }

  const colorClasses = {
    purple: 'text-purple-600',
    blue: 'text-blue-600',
    green: 'text-green-600',
    red: 'text-red-600',
    gray: 'text-gray-600',
    white: 'text-white',
  }

  return (
    <div className={`flex flex-col items-center justify-center ${className}`}>
      <Loader2 
        className={`${sizeClasses[size]} ${colorClasses[color]} animate-spin`}
      />
      {text && (
        <p className="mt-3 text-sm text-gray-600 font-medium">{text}</p>
      )}
    </div>
  )
}

// Fullscreen loading overlay
export function LoadingOverlay({ text = 'Loading...' }) {
  return (
    <div className="fixed inset-0 bg-white/80 backdrop-blur-sm flex items-center justify-center z-50">
      <div className="bg-white rounded-2xl shadow-xl p-8 text-center">
        <LoadingSpinner size="xl" color="purple" text={text} />
      </div>
    </div>
  )
}

// Inline loading state
export function InlineLoader({ text = 'Loading...' }) {
  return (
    <div className="flex items-center gap-3 text-gray-600">
      <Loader2 className="w-5 h-5 animate-spin text-purple-600" />
      <span>{text}</span>
    </div>
  )
}



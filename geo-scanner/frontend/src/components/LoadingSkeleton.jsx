/**
 * Loading Skeleton Components
 * Better UX than spinners - shows content structure while loading
 */

export function CardSkeleton() {
  return (
    <div className="bg-white rounded-lg p-6 shadow animate-pulse">
      <div className="h-4 bg-gray-200 rounded w-3/4 mb-4"></div>
      <div className="h-3 bg-gray-200 rounded w-1/2 mb-3"></div>
      <div className="h-3 bg-gray-200 rounded w-5/6"></div>
    </div>
  )
}

export function MetricCardSkeleton() {
  return (
    <div className="bg-gray-100 rounded-lg p-6 animate-pulse">
      <div className="h-8 bg-gray-300 rounded w-20 mx-auto mb-2"></div>
      <div className="h-4 bg-gray-200 rounded w-24 mx-auto"></div>
    </div>
  )
}

export function TableRowSkeleton() {
  return (
    <tr className="animate-pulse">
      <td className="px-4 py-3">
        <div className="h-4 bg-gray-200 rounded w-32"></div>
      </td>
      <td className="px-4 py-3">
        <div className="h-4 bg-gray-200 rounded w-20"></div>
      </td>
      <td className="px-4 py-3">
        <div className="h-4 bg-gray-200 rounded w-16"></div>
      </td>
    </tr>
  )
}

export function ChartSkeleton() {
  return (
    <div className="bg-white rounded-lg p-6 shadow animate-pulse">
      <div className="h-6 bg-gray-200 rounded w-48 mb-6"></div>
      <div className="h-64 bg-gray-100 rounded flex items-center justify-center">
        <div className="h-40 w-40 bg-gray-200 rounded-full"></div>
      </div>
    </div>
  )
}

export function FormSkeleton() {
  return (
    <div className="space-y-4 animate-pulse">
      <div>
        <div className="h-4 bg-gray-200 rounded w-24 mb-2"></div>
        <div className="h-10 bg-gray-100 rounded w-full"></div>
      </div>
      <div>
        <div className="h-4 bg-gray-200 rounded w-32 mb-2"></div>
        <div className="h-10 bg-gray-100 rounded w-full"></div>
      </div>
      <div>
        <div className="h-4 bg-gray-200 rounded w-28 mb-2"></div>
        <div className="h-10 bg-gray-100 rounded w-full"></div>
      </div>
      <div className="h-12 bg-gray-200 rounded w-full mt-6"></div>
    </div>
  )
}

export function ProcessingStepSkeleton() {
  return (
    <div className="flex items-center gap-4 animate-pulse">
      <div className="h-12 w-12 bg-gray-200 rounded-full flex-shrink-0"></div>
      <div className="flex-1">
        <div className="h-5 bg-gray-200 rounded w-48 mb-2"></div>
        <div className="h-3 bg-gray-100 rounded w-64"></div>
      </div>
    </div>
  )
}

export default {
  CardSkeleton,
  MetricCardSkeleton,
  TableRowSkeleton,
  ChartSkeleton,
  FormSkeleton,
  ProcessingStepSkeleton
}



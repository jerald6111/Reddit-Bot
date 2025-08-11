'use client'

import api from '@/lib/api'
import { useEffect, useState } from 'react'

export default function DashboardPage() {
  const [status, setStatus] = useState<'Running' | 'Stopped'>('Stopped')
  const [loading, setLoading] = useState(false)

  const refresh = async () => {
    const { data } = await api.get('/bot/status')
    setStatus(data.is_running ? 'Running' : 'Stopped')
  }

  useEffect(() => { refresh() }, [])

  const start = async () => { setLoading(true); await api.post('/bot/start'); await refresh(); setLoading(false) }
  const stop = async () => { setLoading(true); await api.post('/bot/stop'); await refresh(); setLoading(false) }

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Dashboard</h1>
      <div className="flex items-center gap-4">
        <div>Status: <span className={status === 'Running' ? 'text-green-600' : 'text-gray-600'}>{status}</span></div>
        <button onClick={start} disabled={loading} className="px-3 py-2 bg-green-600 text-white rounded">Start</button>
        <button onClick={stop} disabled={loading} className="px-3 py-2 bg-red-600 text-white rounded">Stop</button>
      </div>
    </div>
  )
}

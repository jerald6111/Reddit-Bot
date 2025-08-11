'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

type Settings = {
  id: number
  subreddits: string
  min_delay_seconds: number
  max_delay_seconds: number
  skip_probability: number
  post_probability: number
  rate_limit_per_minute: number
}

export default function SettingsPage() {
  const [s, setS] = useState<Settings | null>(null)

  const refresh = async () => {
    const { data } = await api.get('/settings/')
    setS(data)
  }

  useEffect(() => { refresh() }, [])

  const save = async () => {
    if (!s) return
    const { id, ...payload } = s
    await api.put('/settings/', payload)
    refresh()
  }

  if (!s) return null

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Settings</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <label className="space-y-1">
          <span className="text-sm text-gray-600">Subreddits (comma separated)</span>
          <input className="border rounded p-2 w-full" value={s.subreddits} onChange={e => setS({ ...s, subreddits: e.target.value })} />
        </label>
        <label className="space-y-1">
          <span className="text-sm text-gray-600">Min Delay (s)</span>
          <input type="number" className="border rounded p-2 w-full" value={s.min_delay_seconds} onChange={e => setS({ ...s, min_delay_seconds: Number(e.target.value) })} />
        </label>
        <label className="space-y-1">
          <span className="text-sm text-gray-600">Max Delay (s)</span>
          <input type="number" className="border rounded p-2 w-full" value={s.max_delay_seconds} onChange={e => setS({ ...s, max_delay_seconds: Number(e.target.value) })} />
        </label>
        <label className="space-y-1">
          <span className="text-sm text-gray-600">Skip Probability</span>
          <input type="number" step="0.01" className="border rounded p-2 w-full" value={s.skip_probability} onChange={e => setS({ ...s, skip_probability: Number(e.target.value) })} />
        </label>
        <label className="space-y-1">
          <span className="text-sm text-gray-600">Post Probability</span>
          <input type="number" step="0.01" className="border rounded p-2 w-full" value={s.post_probability} onChange={e => setS({ ...s, post_probability: Number(e.target.value) })} />
        </label>
        <label className="space-y-1">
          <span className="text-sm text-gray-600">Rate Limit (per minute)</span>
          <input type="number" className="border rounded p-2 w-full" value={s.rate_limit_per_minute} onChange={e => setS({ ...s, rate_limit_per_minute: Number(e.target.value) })} />
        </label>
      </div>
      <button onClick={save} className="px-3 py-2 bg-blue-600 text-white rounded">Save</button>
    </div>
  )
}

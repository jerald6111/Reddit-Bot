'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

type Log = { id: number; action: string; message: string; subreddit?: string; post_id?: string; comment_id?: string; created_at: string }

export default function LogsPage() {
  const [logs, setLogs] = useState<Log[]>([])

  const refresh = async () => {
    const { data } = await api.get('/logs/recent', { params: { limit: 100 } })
    setLogs(data)
  }

  useEffect(() => { refresh(); const i = setInterval(refresh, 5000); return () => clearInterval(i) }, [])

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Logs</h1>
      <div className="bg-white rounded shadow overflow-auto">
        <table className="w-full text-sm">
          <thead className="bg-gray-50">
            <tr>
              <th className="text-left p-2">Time</th>
              <th className="text-left p-2">Action</th>
              <th className="text-left p-2">Message</th>
              <th className="text-left p-2">Subreddit</th>
              <th className="text-left p-2">Post</th>
              <th className="text-left p-2">Comment</th>
            </tr>
          </thead>
          <tbody>
            {logs.map(l => (
              <tr key={l.id} className="border-t">
                <td className="p-2 whitespace-nowrap">{new Date(l.created_at).toLocaleString()}</td>
                <td className="p-2">{l.action}</td>
                <td className="p-2">{l.message}</td>
                <td className="p-2">{l.subreddit ?? ''}</td>
                <td className="p-2">
                  {l.post_id ? <a className="text-blue-600" href={`https://reddit.com/comments/${l.post_id}`} target="_blank">{l.post_id}</a> : ''}
                </td>
                <td className="p-2">
                  {l.comment_id ? <a className="text-blue-600" href={`https://reddit.com/comments/${l.post_id}/_/${l.comment_id}`} target="_blank">{l.comment_id}</a> : ''}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

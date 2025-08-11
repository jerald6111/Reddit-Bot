'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

type Keyword = { id: number; text: string }
type Resp = { id: number; keyword_id: number; content: string; active: boolean }

export default function ResponsesPage() {
  const [keywords, setKeywords] = useState<Keyword[]>([])
  const [responses, setResponses] = useState<Resp[]>([])
  const [selected, setSelected] = useState<number | ''>('')
  const [content, setContent] = useState('')

  const refresh = async () => {
    const [kres, rres] = await Promise.all([
      api.get('/keywords/'),
      api.get('/responses/', { params: selected ? { keyword_id: selected } : {} }),
    ])
    setKeywords(kres.data)
    setResponses(rres.data)
  }

  useEffect(() => { refresh() }, [selected])

  const add = async () => {
    if (!content.trim() || !selected) return
    await api.post('/responses/', { keyword_id: selected, content })
    setContent('')
    refresh()
  }

  const del = async (r: Resp) => {
    await api.delete(`/responses/${r.id}`)
    refresh()
  }

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Responses</h1>
      <div className="flex gap-2 items-center">
        <select className="border rounded p-2" value={selected} onChange={e => setSelected(e.target.value ? Number(e.target.value) : '')}>
          <option value="">All keywords</option>
          {keywords.map(k => <option key={k.id} value={k.id}>{k.text}</option>)}
        </select>
        <input className="border rounded p-2 flex-1" placeholder="New response" value={content} onChange={e => setContent(e.target.value)} />
        <button onClick={add} className="px-3 py-2 bg-blue-600 text-white rounded">Add</button>
      </div>
      <ul className="divide-y bg-white rounded shadow">
        {responses.map(r => (
          <li key={r.id} className="flex items-center p-2 gap-2">
            <span className="text-xs text-gray-500">#{r.keyword_id}</span>
            <span className="flex-1 whitespace-pre-wrap">{r.content}</span>
            <button onClick={() => del(r)} className="text-sm px-2 py-1 rounded bg-red-100 text-red-600">Delete</button>
          </li>
        ))}
      </ul>
    </div>
  )
}

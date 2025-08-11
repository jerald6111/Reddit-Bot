'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

type Keyword = { id: number; text: string; active: boolean }

export default function KeywordsPage() {
  const [list, setList] = useState<Keyword[]>([])
  const [text, setText] = useState('')

  const refresh = async () => {
    const { data } = await api.get('/keywords/')
    setList(data)
  }

  useEffect(() => { refresh() }, [])

  const add = async () => {
    if (!text.trim()) return
    await api.post('/keywords/', { text })
    setText('')
    refresh()
  }

  const toggle = async (k: Keyword) => {
    await api.put(`/keywords/${k.id}`, { active: !k.active })
    refresh()
  }

  const del = async (k: Keyword) => {
    await api.delete(`/keywords/${k.id}`)
    refresh()
  }

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Keywords</h1>
      <div className="flex gap-2">
        <input className="border rounded p-2 flex-1" placeholder="Add keyword" value={text} onChange={e => setText(e.target.value)} />
        <button onClick={add} className="px-3 py-2 bg-blue-600 text-white rounded">Add</button>
      </div>
      <ul className="divide-y bg-white rounded shadow">
        {list.map(k => (
          <li key={k.id} className="flex items-center p-2 gap-2">
            <span className="flex-1">{k.text}</span>
            <button onClick={() => toggle(k)} className="text-sm px-2 py-1 rounded bg-gray-200">{k.active ? 'Disable' : 'Enable'}</button>
            <button onClick={() => del(k)} className="text-sm px-2 py-1 rounded bg-red-100 text-red-600">Delete</button>
          </li>
        ))}
      </ul>
    </div>
  )
}

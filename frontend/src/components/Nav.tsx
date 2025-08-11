'use client'

import Link from 'next/link'
import { useRouter } from 'next/navigation'

export default function Nav() {
  const router = useRouter()
  const link = (href: string, label: string) => (
    <Link href={href} className="px-3 py-2 hover:bg-gray-100 rounded">
      {label}
    </Link>
  )
  const logout = () => {
    localStorage.removeItem('token')
    router.push('/login')
  }
  return (
    <nav className="flex items-center gap-2 border-b bg-white p-2">
      {link('/(protected)/dashboard', 'Dashboard')}
      {link('/(protected)/keywords', 'Keywords')}
      {link('/(protected)/responses', 'Responses')}
      {link('/(protected)/settings', 'Settings')}
      {link('/(protected)/logs', 'Logs')}
      <button onClick={logout} className="ml-auto text-sm text-gray-500 px-2 py-1 hover:bg-gray-100 rounded">Logout</button>
    </nav>
  )
}

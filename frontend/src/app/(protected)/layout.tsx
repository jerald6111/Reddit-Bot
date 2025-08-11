'use client'

import { useEffect } from 'react'
import { useRouter } from 'next/navigation'
import Nav from '@/components/Nav'

export default function ProtectedLayout({ children }: { children: React.ReactNode }) {
  const router = useRouter()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) router.replace('/login')
  }, [router])

  return (
    <div className="min-h-screen">
      <Nav />
      <div className="p-4 max-w-5xl mx-auto">
        {children}
      </div>
    </div>
  )
}

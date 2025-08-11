import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Reddit Bot Dashboard',
  description: 'Private Reddit bot management dashboard',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen">
        {children}
      </body>
    </html>
  )
}

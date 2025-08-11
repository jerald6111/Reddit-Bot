import Link from 'next/link'

export default function Home() {
  return (
    <main className="flex min-h-screen items-center justify-center">
      <div className="p-6 bg-white shadow rounded space-y-4">
        <h1 className="text-2xl font-semibold">Reddit Bot Dashboard</h1>
        <div className="space-x-4">
          <Link href="/login" className="text-blue-600 hover:underline">Login</Link>
        </div>
      </div>
    </main>
  )
}

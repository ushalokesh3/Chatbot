import React, { useState } from 'react'
import Chat from './components/Chat'
import Upload from './components/Upload'

export default function App() {
  const [dark, setDark] = useState(true)
  return (
    <div className={dark ? 'dark' : ''}>
      <div className="min-h-screen bg-gray-100 dark:bg-gray-900 text-gray-900 dark:text-gray-100">
        <header className="p-4 flex justify-between items-center">
          <h1 className="text-xl font-semibold">AI Test Automation Chatbot</h1>
          <div>
            <button className="btn" onClick={() => setDark(!dark)}>
              Toggle Theme
            </button>
          </div>
        </header>
        <main className="p-4 grid md:grid-cols-3 gap-4">
          <section className="md:col-span-1">
            <Upload />
          </section>
          <section className="md:col-span-2">
            <Chat />
          </section>
        </main>
      </div>
    </div>
  )
}

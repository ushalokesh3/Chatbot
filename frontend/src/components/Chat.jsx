import React, { useState } from 'react'
import axios from 'axios'

export default function Chat() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')

  async function send() {
    if (!input) return
    const msg = { role: 'user', text: input }
    setMessages((m) => [...m, msg])
    setInput('')
    try {
      // Replace with backend endpoint and auth token handling
      const res = await axios.post('http://localhost:8000/chat', { query: input }, { headers: { Authorization: 'Bearer <token>' } })
      setMessages((m) => [...m, { role: 'assistant', text: res.data.answer }])
    } catch (e) {
      setMessages((m) => [...m, { role: 'assistant', text: 'Error: could not get response' }])
    }
  }

  return (
    <div className="flex flex-col h-[70vh]">
      <div className="flex-1 overflow-auto p-4 space-y-3 border rounded">
        {messages.map((m, i) => (
          <div key={i} className={m.role === 'user' ? 'text-right' : 'text-left'}>
            <div className="inline-block p-2 rounded bg-gray-200 dark:bg-gray-700">{m.text}</div>
          </div>
        ))}
      </div>
      <div className="mt-2 flex">
        <input value={input} onChange={(e) => setInput(e.target.value)} className="flex-1 p-2 rounded border" />
        <button onClick={send} className="ml-2 p-2 rounded bg-blue-600 text-white">Send</button>
      </div>
    </div>
  )
}

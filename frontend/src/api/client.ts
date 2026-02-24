const baseUrl = import.meta.env.VITE_API_BASE_URL ?? ''

export type ChatResponse = { reply: string; model: string | null }

export async function sendChat(message: string): Promise<ChatResponse> {
  const res = await fetch(`${baseUrl}/api/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message }),
  })
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || `HTTP ${res.status}`)
  }
  return res.json()
}

export async function healthCheck(): Promise<{ status: string }> {
  const res = await fetch(`${baseUrl}/api/health`)
  if (!res.ok) throw new Error(`Health check failed: ${res.status}`)
  return res.json()
}

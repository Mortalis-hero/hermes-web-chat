import { NextRequest, NextResponse } from 'next/server'

export async function POST(req: NextRequest) {
  try {
    const { message } = await req.json()

    if (!message) {
      return NextResponse.json({ error: 'Message is required' }, { status: 400 })
    }

    // Hermes Gateway endpoint
    const hermesGatewayUrl = process.env.HERMES_GATEWAY_URL || 'http://localhost:8080'
    const hermesApiKey = process.env.HERMES_API_KEY || ''

    // Send to Hermes Gateway
    const response = await fetch(`${hermesGatewayUrl}/api/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': hermesApiKey ? `Bearer ${hermesApiKey}` : '',
      },
      body: JSON.stringify({
        message,
        stream: false,
      }),
    })

    if (!response.ok) {
      throw new Error(`Gateway returned ${response.status}`)
    }

    const data = await response.json()

    return NextResponse.json({
      response: data.response || data.message || 'No response from agent',
    })
  } catch (error) {
    console.error('Chat API error:', error)
    return NextResponse.json(
      { error: 'Failed to connect to Hermes gateway', response: 'Gateway connection failed. Check if Hermes gateway is running.' },
      { status: 500 }
    )
  }
}

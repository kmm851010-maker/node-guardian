import type { Metadata, Viewport } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'LinkPi | 서비스 통합 운영 안내',
  description: '링크파이는 2026년 12월부터 Pi Desktop(SoloHost)으로 통합 운영됩니다.',
}

export const viewport: Viewport = { width: 'device-width', initialScale: 1, viewportFit: 'cover' }

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ko">
      <body style={{ margin: 0, background: '#fff' }}>{children}</body>
    </html>
  )
}

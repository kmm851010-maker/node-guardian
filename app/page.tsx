import Image from 'next/image'
import { TITLE_KO, TITLE_EN, NOTICE_KO, NOTICE_EN } from '@/lib/shutdown-notice'

export const metadata = { title: 'LinkPi | 서비스 통합 운영 안내', robots: { index: false } }

export default function Home() {
  return (
    <main style={{ maxWidth: 720, margin: '0 auto', padding: 24, lineHeight: 1.7, color: '#111827' }}>
      <h1 style={{ fontSize: 26, fontWeight: 800, marginBottom: 16 }}>{TITLE_KO}</h1>
      <Image src="/shutdown_guide.png" alt="Pi Desktop SoloHost LinkPi-NODE" width={1080} height={631} style={{ width: '100%', height: 'auto', borderRadius: 8, marginBottom: 24 }} priority />
      <p style={{ whiteSpace: 'pre-wrap', marginBottom: 40 }}>{NOTICE_KO}</p>
      <hr style={{ margin: '24px 0' }} />
      <h2 style={{ fontSize: 22, fontWeight: 800, marginBottom: 16 }}>{TITLE_EN}</h2>
      <p style={{ whiteSpace: 'pre-wrap' }}>{NOTICE_EN}</p>
    </main>
  )
}

export const dynamic = 'force-dynamic'

import { NextResponse } from 'next/server'

// 1.4.0 = 서버 호출 없이 종료 안내만 표시하는 최종 버전
const DOWNLOAD_URL = 'https://github.com/kmm851010-maker/node-guardian/releases/latest/download/NodeGuardian.exe'

export async function GET() {
  return NextResponse.json({
    required_version: '1.4.0',
    download_url: DOWNLOAD_URL,
    shutdown: true,
  })
}

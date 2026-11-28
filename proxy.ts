import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

// 링크파이 종료: 버전 안내 API만 남기고 나머지 API는 410, 모든 페이지는 종료 안내(/)로 연결
const ALLOWED_API = new Set(['/api/guardian-version', '/api/app-version'])
const STATIC_FILE = /\.(png|jpe?g|webp|svg|ico|txt|json|js|css|woff2?)$/i

export function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl
  const path = pathname.toLowerCase().replace(/\/+$/, '')

  // API 판정은 확장자·대소문자·끝 슬래시와 무관하게 먼저 한다
  if (path === '/api' || path.startsWith('/api/')) {
    if (ALLOWED_API.has(path)) return NextResponse.next()
    return NextResponse.json(
      { shutdown: true, error: 'LinkPi service has ended. Please use LinkPi-NODE on Pi Desktop (SoloHost).' },
      { status: 410 },
    )
  }
  if (path === '' || STATIC_FILE.test(path)) return NextResponse.next()
  return NextResponse.rewrite(new URL('/', request.url))
}

export const config = {
  matcher: ['/((?!_next/static|_next/image).*)'],
}

"""우리동네플러스 ERP(직원용) 서버가 보낸 요청 확인.

ERP는 Google Apps Script가 회사 계정(sales@arndcn.com)으로 실행되며, 요청마다 Google이 서명한 ID 토큰
(ScriptApp.getIdentityToken)을 붙인다. 여기서는 Google tokeninfo로 서명·만료를 확인하고, 계정과 대상(aud)이
허용 목록에 있을 때만 통과시킨다. 공유 비밀번호를 두지 않는다.
  ERP_SERVICE_EMAILS : 허용 계정(쉼표, 기본 sales@arndcn.com)
  ERP_ID_AUD         : 허용 대상(ERP Apps Script 프로젝트의 OAuth 클라이언트 ID, 쉼표). 비어 있으면 ERP 접속을 받지 않는다.
"""
import hashlib, json, os, time, urllib.parse, urllib.request

_CACHE = {}
TOKENINFO = 'https://oauth2.googleapis.com/tokeninfo?id_token='


def _set(name, default=''):
    return {x.strip().lower() if name == 'ERP_SERVICE_EMAILS' else x.strip()
            for x in os.environ.get(name, default).split(',') if x.strip()}


def _fetch(token):
    with urllib.request.urlopen(TOKENINFO + urllib.parse.quote(token, safe=''), timeout=8) as r:
        return json.loads(r.read().decode())


def verify(token):
    """맞으면 {'email', 'exp'}, 아니면 None."""
    if not token or len(token) > 4096:
        return None
    auds = _set('ERP_ID_AUD')
    if not auds:
        return None
    k = hashlib.sha256(token.encode()).hexdigest()
    hit = _CACHE.get(k)
    now = time.time()
    if hit:
        return hit if hit['exp'] > now else None
    try:
        c = _fetch(token)
    except Exception:
        return None
    try:
        exp = int(c.get('exp') or 0)
    except (TypeError, ValueError):
        return None
    ok = (c.get('iss') in ('accounts.google.com', 'https://accounts.google.com')
          and str(c.get('email_verified')).lower() == 'true'
          and str(c.get('email') or '').lower() in _set('ERP_SERVICE_EMAILS', 'sales@arndcn.com')
          and c.get('aud') in auds and exp > now)
    if not ok:
        return None
    if len(_CACHE) > 500:
        _CACHE.clear()
    _CACHE[k] = out = {'email': str(c['email']).lower(), 'exp': exp}
    return out

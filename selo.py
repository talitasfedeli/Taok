
import json
from http.server import BaseHTTPRequestHandler

def _cors(h):
    h.send_header("Access-Control-Allow-Origin", "*")
    h.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
    h.send_header("Access-Control-Allow-Headers", "Content-Type")

def _json(h, code, payload):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    h.send_response(code)
    h.send_header("Content-Type", "application/json; charset=utf-8")
    _cors(h)
    h.send_header("Content-Length", str(len(body)))
    h.end_headers()
    h.wfile.write(body)

def _body(h):
    try:
        length = int(h.headers.get("Content-Length") or 0)
    except Exception:
        length = 0
    if length <= 0:
        return {}
    try:
        return json.loads(h.rfile.read(length).decode("utf-8") or "{}")
    except Exception:
        return {}

def _query(h):
    from urllib.parse import urlparse, parse_qs
    q = parse_qs(urlparse(h.path).query)
    return {k: v[0] for k, v in q.items()}

SELOS = {
    "TAOK-2026-FOR-8841": {"codigo": "TAOK-2026-FOR-8841", "status": "Obra Regularizada", "cidade": "Fortaleza — CE", "diagnostico": 100, "valido": True}
}

def verificar_selo(codigo=""):
    codigo = (codigo or "").strip().upper()
    if not codigo:
        return 400, {"ok": False, "erro": "codigo_obrigatorio", "mensagem": "Informe o código do selo."}
    if codigo in SELOS:
        return 200, {"ok": True, "valido": True, "selo": SELOS[codigo], "mensagem": "Selo válido nesta demonstração: obra regularizada, diagnóstico 100/100, Fortaleza-CE. Confirme a ART também no CREA-CE.", "fonte": "python-vercel"}
    return 200, {"ok": True, "valido": False, "codigo": codigo, "mensagem": "Selo não encontrado nesta demonstração. Confira o código — o exemplo válido é TAOK-2026-FOR-8841.", "fonte": "python-vercel"}

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204); _cors(self); self.end_headers()
    def do_GET(self):
        q = _query(self)
        code, payload = verificar_selo(q.get("codigo", ""))
        _json(self, code, payload)
    def do_POST(self):
        d = _body(self)
        code, payload = verificar_selo(str(d.get("codigo") or ""))
        _json(self, code, payload)
    def log_message(self, *a, **k):
        pass

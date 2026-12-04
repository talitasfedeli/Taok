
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

def _brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def calcular_art(valor_obra=0, tipo_servico="Reforma"):
    try:
        valor = float(valor_obra or 0)
    except Exception:
        valor = 0
    if valor < 0:
        valor = 0
    taxa = 285.59 if valor > 15000 else 108.39
    faixa = "Faixa 2 — acima de R$ 15.000" if valor > 15000 else "Faixa 1 — até R$ 15.000"
    honorario = 950.00
    total = round(taxa + honorario, 2)
    return 200, {"ok": True, "valor_obra": valor, "tipo_servico": tipo_servico, "faixa": faixa, "taxa_art": taxa, "taxa_art_formatado": _brl(taxa), "honorario_estimado": honorario, "honorario_formatado": _brl(honorario), "total": total, "total_formatado": _brl(total), "fonte_tabela": "Tabela A — ART de obra ou serviço, CONFEA 2026: até R$ 15.000 = R$ 108,39 • acima de R$ 15.000 = R$ 285,59", "fonte": "python-vercel"}

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204); _cors(self); self.end_headers()
    def do_GET(self):
        q = _query(self)
        code, payload = calcular_art(q.get("valor", q.get("valor_obra", 12000)), q.get("tipo", "Reforma"))
        _json(self, code, payload)
    def do_POST(self):
        d = _body(self)
        code, payload = calcular_art(d.get("valor_obra", d.get("valor", 0)), str(d.get("tipo_servico") or d.get("tipo") or "Reforma"))
        _json(self, code, payload)
    def log_message(self, *a, **k):
        pass

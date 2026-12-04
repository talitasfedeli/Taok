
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

def calcular_risco(obra_em_andamento=False, placa_visivel=False, tipo_obra="Residencial"):
    if obra_em_andamento and not placa_visivel:
        nivel, mensagem = "alto", "Risco alto (sinal visível): obra em andamento sem placa com CREA. Recomendado: fazer o check-up e solicitar proposta gratuita."
    elif obra_em_andamento and placa_visivel:
        nivel, mensagem = "menor", "Risco menor: obra em andamento com placa visível. Ainda vale conferir ART e alvará no check-up."
    else:
        nivel, mensagem = "baixo/indeterminado", "Risco baixo/indeterminado pelos sinais informados. Se for iniciar obra, comece pela ART."
    return 200, {"ok": True, "nivel": nivel, "tipo_obra": tipo_obra, "mensagem": mensagem, "fonte": "python-vercel"}

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204); _cors(self); self.end_headers()
    def do_GET(self):
        _json(self, 200, {"ok": True, "endpoint": "risco", "metodo": "POST", "exemplo": {"obra_em_andamento": True, "placa_visivel": False, "tipo_obra": "Residencial"}})
    def do_POST(self):
        d = _body(self)
        code, payload = calcular_risco(bool(d.get("obra_em_andamento")), bool(d.get("placa_visivel")), str(d.get("tipo_obra") or "Residencial"))
        _json(self, code, payload)
    def log_message(self, *a, **k):
        pass

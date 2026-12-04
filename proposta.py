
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

import time, random

def criar_proposta(bairro="", tipo_servico="Reforma", urgencia="Quero entender primeiro"):
    bairro = (bairro or "").strip()
    if not bairro:
        return 400, {"ok": False, "erro": "bairro_obrigatorio", "mensagem": "Selecione o bairro para solicitar a proposta."}
    sufixo = str(int(time.time()))[-4:] + f"{random.randint(10,99)}"
    protocolo = f"TAOK-PROP-{sufixo}"
    return 200, {"ok": True, "protocolo": protocolo, "bairro": bairro, "tipo_servico": tipo_servico, "urgencia": urgencia, "prazo_resposta": "até 24h (fluxo da demonstração)", "moedas_ganhas": 50, "xp_ganho": 20, "mensagem": f"Proposta solicitada! Protocolo: {protocolo}. Um engenheiro parceiro avaliaria e responderia em até 24h.", "persistencia": "demonstracao — sem banco de dados nesta versão; nada é salvo no servidor", "fonte": "python-vercel"}

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204); _cors(self); self.end_headers()
    def do_GET(self):
        _json(self, 200, {"ok": True, "endpoint": "proposta", "metodo": "POST", "exemplo": {"bairro": "Messejana", "tipo_servico": "Reforma", "urgencia": "Neste mês"}})
    def do_POST(self):
        d = _body(self)
        code, payload = criar_proposta(str(d.get("bairro") or ""), str(d.get("tipo_servico") or d.get("tipo") or "Reforma"), str(d.get("urgencia") or "Quero entender primeiro"))
        _json(self, code, payload)
    def log_message(self, *a, **k):
        pass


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

BAIRROS = ["Aldeota","Barra do Ceará","Benfica","Bom Jardim","Carlito Pamplona","Centro","Cidade dos Funcionários","Cocó","Conjunto Ceará","Dionísio Torres","Fátima","Granja Portugal","Henrique Jorge","Jacarecanga","Jangurussu","Jardim Iracema","Joaquim Távora","José Bonifácio","José Walter","Lagoa Redonda","Luciano Cavalcante","Meireles","Messejana","Mondubim","Montese","Mucuripe","Papicu","Parangaba","Parque Araxá","Passaré","Praia de Iracema","Rodolfo Teófilo","Sabiaguaba","São Gerardo","Serrinha","Varjota","Vila Velha"]
MAPA = [{"bairro": "Meireles", "pct": 72}, {"bairro": "Aldeota", "pct": 68}, {"bairro": "Centro", "pct": 51}, {"bairro": "Messejana", "pct": 38}, {"bairro": "Parangaba", "pct": 29}, {"bairro": "Barra do Ceará", "pct": 24}]

def listar_bairros():
    mapa = []
    for item in MAPA:
        pct = item["pct"]
        mapa.append({"bairro": item["bairro"], "pct": pct, "faltam_para_mutirao": max(0, 70-pct), "mutirao_desbloqueado": pct >= 70})
    ranking = sorted(MAPA, key=lambda x: x["pct"], reverse=True)
    return 200, {"ok": True, "bairros": BAIRROS, "total_bairros": len(BAIRROS), "mapa": mapa, "ranking": ranking, "aviso": "Percentuais ilustrativos da demonstração, não são dados oficiais da Prefeitura.", "fonte": "python-vercel"}

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204); _cors(self); self.end_headers()
    def do_GET(self):
        code, payload = listar_bairros(); _json(self, code, payload)
    def do_POST(self):
        code, payload = listar_bairros(); _json(self, code, payload)
    def log_message(self, *a, **k):
        pass

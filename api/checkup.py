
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

BAIRROS_VALIDOS = ["Aldeota","Barra do Ceará","Benfica","Bom Jardim","Carlito Pamplona","Centro","Cidade dos Funcionários","Cocó","Conjunto Ceará","Dionísio Torres","Fátima","Granja Portugal","Henrique Jorge","Jacarecanga","Jangurussu","Jardim Iracema","Joaquim Távora","José Bonifácio","José Walter","Lagoa Redonda","Luciano Cavalcante","Meireles","Messejana","Mondubim","Montese","Mucuripe","Papicu","Parangaba","Parque Araxá","Passaré","Praia de Iracema","Rodolfo Teófilo","Sabiaguaba","São Gerardo","Serrinha","Varjota","Vila Velha"]

def calcular_checkup(tem_art=False, tem_alvara=False, tem_engenheiro=False, bairro="", consentimento=False):
    bairro = (bairro or "").strip()
    if not bairro:
        return 400, {"ok": False, "erro": "bairro_obrigatorio", "mensagem": "Selecione o bairro para gerar o diagnóstico. É só o bairro, nunca o endereço."}
    if not consentimento:
        return 400, {"ok": False, "erro": "consentimento_obrigatorio", "mensagem": "Marque o consentimento para continuar."}
    score = (40 if tem_art else 0) + (35 if tem_alvara else 0) + (25 if tem_engenheiro else 0)
    if score >= 100:
        nivel, mensagem = "TAOK", "Parabéns! Sua obra está TáOK na demonstração. Selo de exemplo: TAOK-2026-FOR-8841"
    elif score >= 60:
        nivel, mensagem = "QUASE TAOK", f"Faltam {100-score} pontos. Veja seu plano de 4 passos."
    elif score > 0:
        nivel, mensagem = "EM REGULARIZAÇÃO", f"Faltam {100-score} pontos. Veja seu plano de 4 passos."
    else:
        nivel, mensagem = "NAO TAOK", "Sem ART, alvará e engenheiro, o risco é alto. Comece pelo passo 1 do plano — é gratuito."
    return 200, {"ok": True, "score": score, "nivel": nivel, "mensagem": mensagem, "bairro": bairro, "bairro_valido": bairro in BAIRROS_VALIDOS, "faltam_pontos": 100-score, "moedas_ganhas": 10, "xp_ganho": 10, "detalhe_pontos": {"art": 40 if tem_art else 0, "alvara": 35 if tem_alvara else 0, "engenheiro": 25 if tem_engenheiro else 0}, "fonte": "python-vercel"}

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204); _cors(self); self.end_headers()
    def do_GET(self):
        _json(self, 200, {"ok": True, "endpoint": "checkup", "metodo": "POST", "exemplo": {"tem_art": True, "tem_alvara": True, "tem_engenheiro": False, "bairro": "Messejana", "consentimento": True}, "criterio": "ART 40 pts + Alvará 35 pts + Engenheiro 25 pts = 100"})
    def do_POST(self):
        d = _body(self)
        code, payload = calcular_checkup(bool(d.get("tem_art")), bool(d.get("tem_alvara")), bool(d.get("tem_engenheiro")), str(d.get("bairro") or ""), bool(d.get("consentimento")))
        _json(self, code, payload)
    def log_message(self, *a, **k):
        pass

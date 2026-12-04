# TáOK — API Python na Vercel

Site estático (`index.html`) + API em Python (pasta `api/`), no mesmo
repositório. A Vercel publica o site e transforma cada arquivo de
`api/` numa função serverless.

## Endpoints

| Rota | Método | O que faz |
|---|---|---|
| `/api/checkup` | POST | Score do Check-up: ART 40 + Alvará 35 + Engenheiro 25. Exige bairro + consentimento. Retorna score, nível, +10 TáCoins / +10 XP |
| `/api/calculadora` | GET / POST | Taxa ART CONFEA 2026: até R$ 15.000 = R$ 108,39; acima = R$ 285,59. Honorário estimado R$ 950. Ex.: R$ 12.000 → total R$ 1.058,39 |
| `/api/selo` | GET / POST | Verifica o selo. Válido na demonstração: `TAOK-2026-FOR-8841` |
| `/api/proposta` | POST | Gera protocolo `TAOK-PROP-######`, +50 TáCoins / +20 XP, prazo de 24h (demonstração) |
| `/api/bairros` | GET | 37 bairros selecionáveis + mapa (Meireles 72%, Aldeota 68%, Centro 51%, Messejana 38%, Parangaba 29%, Barra do Ceará 24%) e ranking |
| `/api/risco` | POST | Risco por sinais visíveis: obra em andamento + placa com CREA |

Exemplo:

```bash
curl -X POST https://SEU-SITE.vercel.app/api/checkup \
  -H "Content-Type: application/json" \
  -d '{"tem_art":true,"tem_alvara":true,"tem_engenheiro":false,"bairro":"Messejana","consentimento":true}'
# {"ok": true, "score": 75, "nivel": "QUASE TAOK", ...}
```

## Como o site usa a API

O `index.html` calcula primeiro no navegador (nunca trava) e depois
confirma na API Python. Se a API responder, aparece no topo:
“🟢 API Python online na Vercel”. Se não responder (prévia local,
sem internet), aparece “⚪ modo local ativo” e tudo continua igual.

## Limites honestos desta versão

- **Nada é salvo no servidor.** A Vercel é serverless: cada chamada
  roda e termina. Check-ups, propostas e moedas **não** ficam
  guardados — o progresso continua no `localStorage` do navegador,
  como na demonstração atual.
- Para salvar de verdade, o próximo passo é um banco externo
  (ex.: Vercel Postgres, Supabase ou Neon) ligado a estes endpoints.
- Sem dependências: só biblioteca padrão do Python
  (`http.server`), por isso `requirements.txt` está vazio de pacotes.

## Testar localmente

```bash
python -m pytest tests/ -q
# ou, sem pytest:
python tests/test_api.py
```

## Estrutura

```
index.html          site (já ligado na API, com reserva local)
vercel.json         configuração da Vercel
requirements.txt    (vazio de pacotes — só stdlib)
api/
  checkup.py  calculadora.py  selo.py
  proposta.py bairros.py      risco.py
tests/test_api.py   testes das regras de negócio
INSTRUCOES.md       passo a passo de publicação
```

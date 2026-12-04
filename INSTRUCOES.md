# Como publicar — TáOK com Python na Vercel

Você já integrou o Git à Vercel, então é só colocar estes arquivos
na **raiz** do repositório `Taok` e fazer commit. A Vercel faz o
deploy sozinha.

## 1. Descompacte e confira

Dentro do ZIP:

- `index.html` → substitui o atual (mesmo nome, na raiz)
- `api/` → pasta nova, na raiz, com 6 arquivos `.py`
- `vercel.json`, `requirements.txt`, `.gitignore` → na raiz
- `README.md`, `INSTRUCOES.md`, `tests/` → podem ir junto

Estrutura final no GitHub:

```
Taok/
  index.html
  vercel.json
  requirements.txt
  api/
    checkup.py
    calculadora.py
    selo.py
    proposta.py
    bairros.py
    risco.py
```

⚠️ A pasta tem que se chamar exatamente `api` e ficar na raiz.
É isso que a Vercel reconhece como Python.

## 2. Suba no GitHub

Opção simples (pelo site):

1. Abra o repositório → **Add file → Upload files**
2. Arraste o `index.html`, o `vercel.json`, o `requirements.txt`
   e a pasta `api` inteira
3. **Commit changes**

## 3. Aguarde o deploy da Vercel

1. Abra o painel da Vercel → seu projeto → **Deployments**
2. Espere o status ficar **Ready** (normalmente 1–2 min)
3. Abra o link do site

## 4. Teste na hora (checklist do pitch)

- [ ] No topo aparece **“🟢 API Python online na Vercel”**
- [ ] Check-up: bairro **Messejana** + consentimento → diagnóstico
      aparece e, logo abaixo, **“✓ Confirmado pela API Python”**
- [ ] Calculadora: **R$ 12.000 → ART R$ 108,39 → total R$ 1.058,39**;
      troque para **R$ 20.000 → ART R$ 285,59**
- [ ] Selo: **TAOK-2026-FOR-8841** → válido
- [ ] Mapa: clicar em **Messejana** abre o painel do bairro
      (continua como antes)

Teste direto da API no navegador (cole na barra de endereços):

```
https://SEU-SITE.vercel.app/api/bairros
https://SEU-SITE.vercel.app/api/calculadora?valor=12000
https://SEU-SITE.vercel.app/api/selo?codigo=TAOK-2026-FOR-8841
```

Tem que abrir um texto JSON. Se abrir, o Python está no ar.

## Se algo der errado

- **Aparece “⚪ modo local ativo”:** o site continua funcionando
  igual para o pitch — só a confirmação Python não veio. Confira
  se a pasta `api/` ficou na raiz e se o deploy ficou **Ready**.
- **Erro no deploy:** abra o deployment → **Build Logs** na Vercel
  e veja a primeira linha de erro. Os endpoints não usam nenhuma
  biblioteca externa, então não é erro de instalação.
- **Não troque a versão em cima da hora do pitch sem testar:**
  suba, abra o link da Vercel, passe pelo checklist acima e só
  então use esse link na apresentação.

## O que dizer para a banca

> “O front continua leve, mas agora os cálculos do check-up, da
> taxa da ART e a verificação do selo rodam em Python, como
> funções serverless na Vercel. Se a API cair, o site segue no
> modo local. O próximo passo técnico é ligar um banco externo
> para salvar check-ups e propostas de verdade.”

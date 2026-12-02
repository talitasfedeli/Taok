# TÁOK! — Regularização de Obras em Fortaleza-CE

> **Não punir quem está irregular. Fazer ficar TáOK ser mais fácil e mais barato do que continuar irregular.**

Protótipo acadêmico — Hackathon de Engenharia Civil + Tecnologia.
Tema principal: **identificar obras irregulares, incentivar a regularização e ampliar a emissão de ART.**

**Demo ao vivo:** `https://SEU-USUARIO.github.io/taok/` *(trocar SEU-USUARIO pelo seu usuário do GitHub)*
**Arquivo principal:** `index.html` — arquivo único, sem build, sem backend.

---

## O problema

A maioria das obras começa sem ART e sem Alvará. Não é só má-fé — é falta de informação, medo de multa e falta de um caminho fácil.

- O cidadão não sabe por onde começar, nem quanto custa.
- O engenheiro não acha cliente qualificado.
- A Prefeitura / CREA não sabe onde priorizar fiscalização **educativa**.

## A solução — jornada em 4 passos

1. **Diagnóstico em 30 segundos** — Score 0 a 100
2. **Custo real com taxa oficial** — Calculadora CREA-CE
3. **Conexão com engenheiro qualificado** — Proposta em até 24h
4. **Selo verificável** — QR + código validável por qualquer pessoa

## Para quem é

| Público | O que ganha |
| :--- | :--- |
| **Cidadão** (ex: Dona Maria, de Messejana) | Sabe se sua obra está regular, quanto custa e por onde começar. Usa grátis. |
| **Engenheiro** | Recebe lead qualificado por bairro (dor + bairro + tipo de obra). Paga por lead. |
| **Prefeitura / CREA** | Dados agregados por bairro para priorizar mutirões educativos. Nunca recebe dado individual. |

## Princípios — não violados

1. **Nunca acusar.** O app estima risco/probabilidade, nunca diz "esta obra é irregular".
2. **Transparência de preço.** Sempre separar TAXA OFICIAL CREA-CE de HONORÁRIO DO ENGENHEIRO.
3. **LGPD by design (Lei 13.709/2018).** Coleta apenas bairro + respostas. Nunca nome, CPF, endereço exato ou foto da fachada. Consentimento desmarcado por padrão + botão "Apagar meus dados".
4. **Dados simulados sinalizados.** Engenheiros, honorários e mapa são demonstrativos. A taxa da ART é oficial.
5. **Selo não falsificável em 2 cliques.** No produto real, só liberado após validação da ART por engenheiro.
6. **Sem scraping de órgão público.** Integração por direcionamento + tabela oficial embutida. Na fase 2, com convênio, validação automática.

## Funcionalidades

- [x] Check-up TáOK — ART 40 pts + Alvará 35 pts + Engenheiro 25 pts (critério explicado no app)
- [x] Calculadora oficial de custo da ART — Tabela CONFEA 2026
- [x] Calculadora de Risco de Irregularidade — perguntas indiretas, sem acusação
- [x] Plano para ficar TáOK — 4 passos com custo e prazo
- [x] Mapa de Regularidade — Leaflet + dados agregados por bairro
- [x] Engenheiros parceiros — ranking + solicitar proposta (1x, +10 pts)
- [x] Verificar Selo — código demo `TAOK-2026-FOR-8841`
- [x] Sinalizar Obra — anônima, só bairro + observação
- [x] Tela do Selo — certificado verificável
- [x] Tela Fontes Oficiais — Fortaleza em Mapas + SEUMA + CREA-CE
- [x] Gamificação — Trilha, moedas, medalhas, ranking, loja

## Calculadora ART — Tabela Oficial CONFEA 2026

Fonte: Tabela A — ART de obra ou serviço, CONFEA 2026 (Decisão Plenária 0450/2025).

| Valor do contrato / obra | Taxa ART |
| :--- | :--- |
| Até R$ 15.000 | **R$ 108,39** (Faixa 1) |
| Acima de R$ 15.000 | **R$ 285,59** (Faixa 2) |

**Total estimado = Taxa oficial CREA-CE + Honorário estimado do engenheiro**

Exemplo: obra R$ 12.000 em Messejana → `R$ 108,39 + R$ 950 (média) = R$ 1.058,39`

> Honorário NÃO é tabelado pelo CREA. O valor exibido é estimativa simulada por bairro e tipo de serviço (Laudo -30%, Projeto +40%). Sempre conferir ART no site oficial: https://www.creace.org.br/

## Fontes Oficiais — integração

O TÁOK não substitui os órgãos. Ele orienta e direciona para a fonte oficial de cada etapa.

### 1. Fortaleza em Mapas — Iplanfor / Prefeitura de Fortaleza
- +500 mapas georreferenciados, limites dos 121 bairros (Decreto 14.498/2019), uso do solo, redes e dados tributários.
- O TÁOK usa: base territorial oficial, limite de bairro, camada de uso do solo.
- Link: https://mapas.fortaleza.ce.gov.br/

### 2. SEUMA — Secretaria Municipal de Urbanismo e Meio Ambiente
- Portal SEUMA / Fortaleza Online: Consulta Prévia de Adequabilidade Locacional, Alvará de Construção, Alvará de Reforma e Ampliação, Licenciamento Digital Autodeclaratório.
- O TÁOK usa: dizer ao cidadão exatamente qual serviço pedir, em qual ordem, com qual documento.
- Links: https://portal.seuma.fortaleza.ce.gov.br/ e https://urbanismoemeioambiente.fortaleza.ce.gov.br/

### 3. CREA-CE — Conselho Regional de Engenharia e Agronomia do Ceará
- Tabela oficial da ART + consulta pública de ART.
- O TÁOK usa: taxa oficial 2026 na calculadora + botão "Conferir ART no site oficial".
- Link: https://www.creace.org.br/

**Fluxo oficial:** Fortaleza em Mapas (bairro + uso do solo) → SEUMA (Adequabilidade → Alvará) → CREA-CE (ART) → TÁOK (Selo).

### ⚠ Esclarecimento sobre "URBS"

Em Fortaleza **não existe URBS**. A URBS é a empresa de urbanização de **Curitiba**.
O equivalente em Fortaleza é a **SEUMA** (licenciamento) + **Fortaleza em Mapas / Iplanfor** (mapas e uso do solo).
Se um jurado perguntar "cadê o URBS?", responda isso — demonstra que o projeto pesquisou a estrutura real da cidade.

## Cobertura territorial — 121 bairros oficiais

Fortaleza possui **121 bairros oficiais** (Decreto nº 14.498, de 18 de setembro de 2019).
Fonte: Prefeitura / Iplanfor — Fortaleza em Bairros + Decreto 14.498/2019.

Todos os selects do app carregam os 121 bairros. O select é pesquisável por digitação (ex: digite `Mes` para Messejana, `Jan` para Jangurussu).
O mapa mantém 5 pins simulados para demonstração — check-up, calculadora e sinalização funcionam para os 121.

- Aeroporto
- Aerolândia
- Aldeota
- Alto da Balança
- Álvaro Weyne
- Amadeu Furtado
- Ancuri
- Antônio Bezerra
- Aracapé
- Autran Nunes
- Barra do Ceará
- Barroso
- Bela Vista
- Benfica
- Boa Vista
- Bom Futuro
- Bom Jardim
- Bonsucesso
- Cais do Porto
- Cajazeiras
- Cambeba
- Canindezinho
- Carlito Pamplona
- Centro
- Cidade 2000
- Cidade dos Funcionários
- Coaçu
- Cocó
- Conjunto Ceará I
- Conjunto Ceará II
- Conjunto Esperança
- Conjunto Palmeiras
- Couto Fernandes
- Cristo Redentor
- Curió
- Damas
- De Lourdes
- Demócrito Rocha
- Dias Macedo
- Dionísio Torres
- Dom Lustosa
- Edson Queiroz
- Ellery
- Engenheiro Luciano Cavalcante
- Farias Brito
- Fátima
- Floresta
- Genibaú
- Granja Lisboa
- Granja Portugal
- Guajeru
- Guararapes
- Henrique Jorge
- Itaoca
- Itaperi
- Jacarecanga
- Jangurussu
- Jardim América
- Jardim Cearense
- Jardim das Oliveiras
- Jardim Guanabara
- Jardim Iracema
- Joaquim Távora
- José Bonifácio
- José de Alencar
- José Walter
- João XXIII
- Jóquei Clube
- Lagoa Redonda
- Manuel Dias Branco
- Maraponga
- Meireles
- Messejana
- Mondubim
- Monte Castelo
- Montese
- Moura Brasil
- Mucuripe
- Novo Mondubim
- Olavo Oliveira
- Padre Andrade
- Panamericano
- Papicu
- Parangaba
- Parque Araxá
- Parque Dois Irmãos
- Parque Iracema
- Parque Manibura
- Parque Santa Maria
- Parque Santa Rosa
- Parque São José
- Parquelândia
- Parreão
- Passaré
- Paupina
- Pedras
- Pici
- Pirambu
- Planalto Ayrton Senna
- Praia de Iracema
- Praia do Futuro I
- Praia do Futuro II
- Presidente Kennedy
- Presidente Vargas
- Quintino Cunha
- Raquel de Queiroz
- Rodolfo Teófilo
- Sabiaguaba
- Salinas
- São Bento
- São Gerardo
- São João do Tauape
- Sapiranga / Coité
- Serrinha
- Siqueira
- Varjota
- Vicente Pinzon
- Vila Manoel Sátiro
- Vila Peri
- Vila União
- Vila Velha

## Gamificação — baseada em cases reais

Referência: https://trendings.com.br/inovacao/conheca-6-exemplos-de-gamificacao-na-pratica/

| Case do artigo | Como aplicamos |
| :--- | :--- |
| **Guiaderodas** — storytelling + pontos, moedas e medalhas por fase | Trilha contada como a história da Dona Maria, de Messejana. Moedas + medalhas por missão. |
| **Saint-Gobain (Academia Abrasivos)** — trilhas, ranking, moedas → loja virtual | Loja de Recompensas: moedas trocáveis por benefícios reais. |
| **Sicredi (CRM Play)** — mundo que perdeu as cores, cada ação devolve cor | Bairro vermelho = "sem cor", bairro verde >70% = "recuperou a cor" + Selo Coletivo. |
| **Heineken (BFF)** — competição saudável + prêmio por empenho | Ranking de Bairros — competição entre bairros, nunca entre vizinhos. Prêmio coletivo: Mutirão TáOK. |
| **Decathlon** — capacitação por módulos | Trilha em 5 módulos — cada missão ensina 1 documento. |
| **CPFL — "Nosso Jeito de Ser"** — personagem guia a jornada | Personagem-guia Dona Maria. Não usamos 4 personagens — 1 basta. |

**Trilha TáOK — 5 Missões:**
1. Fazer check-up → +10 moedas — Medalha Explorador
2. Calcular risco → +20 moedas — Medalha Observador
3. Calcular custo ART → +20 moedas — Medalha Planejador
4. Falar com engenheiro → +50 moedas — Medalha Regularizador
5. Conquistar selo → +100 moedas — Medalha TáOK Ouro

**Loja de Recompensas:**
- 50 moedas = 10% OFF em loja parceira
- 80 moedas = Kit Selo para fachada
- 120 moedas = Prioridade no Mutirão TáOK

Níveis: Iniciante → Explorador → Regularizador → Mestre TáOK. Progresso salvo em `localStorage`.

## Design — visual corporativo

- Paleta: azul-marinho `#0A1F33 / #0F2A44` + verde-petróleo `#0E9A7B` + cinza `#EEF1F4` + dourado discreto `#C5A880`
- Tipografia: Sora (títulos) + Inter (texto)
- Layout: desktop first, `max-w-5xl`, navegação inferior no celular
- Tabelas para dados financeiros (calculadora parece orçamento de engenharia)
- Emojis com moderação — preferir números, labels e hierarquia
- Selo com cara de documento oficial — borda tracejada, código mono-espaçado, badge "VERIFICÁVEL"

## Como rodar

```bash
# Opção 1 — direto no navegador
# Renomeie TAOK-v5.html para index.html e abra com duplo clique

# Opção 2 — GitHub Pages
# 1. Crie o repositório `taok`
# 2. Suba o arquivo como `index.html`
# 3. Settings > Pages > Branch: main > Save
# 4. Acesse https://SEU-USUARIO.github.io/taok/
```

Sem build, sem backend, sem `npm install`. Um único `index.html` (Tailwind + Leaflet via CDN).

## Como testar em 2 minutos

- [ ] **Check-up:** marque o consentimento LGPD → responda ART/Alvará/Engenheiro → veja score + bairro salvos
- [ ] **Calculadora:** digite R$ 12.000 → taxa deve ser R$ 108,39. Digite R$ 20.000 → taxa deve ser R$ 285,59
- [ ] **Bairros:** no select, digite `Jan` → deve aparecer Jangurussu. Digite `Mes` → Messejana
- [ ] **Fontes Oficiais:** abra a tela → clique nos 3 links → leia o box do URBS
- [ ] **Trilha:** marque Missão 1 como feita → moedas sobem no Hero
- [ ] **Loja:** tente resgatar sem saldo → deve bloquear e direcionar para a Trilha
- [ ] **Verificar Selo:** digite `TAOK-2026-FOR-8841` → deve ser Válido. Outro código → Não encontrado
- [ ] **Mapa:** abra o Mapa — não pode ficar cinza (se ficar, recarregue e aguarde o `invalidateSize`)

## Estrutura do repositório

```
taok/
├── index.html   # App completo (v5 — 121 bairros + Fontes Oficiais + Gamificação)
└── README.md    # Este arquivo
```

## Roteiro de pitch (frase pronta)

> "Nossa gamificação não é ponto por ponto. Ela segue 3 cases validados: o storytelling com moedas e medalhas do **Guiaderodas**, as moedas trocáveis em loja da **Saint-Gobain**, e o mundo que recupera a cor do **Sicredi**. E nossa integração não inventa órgão: seguimos o fluxo oficial — **Fortaleza em Mapas → SEUMA → CREA-CE** — cobrindo os **121 bairros** de Fortaleza."

## Avisos legais

- Protótipo acadêmico para avaliação em hackathon. Engenheiros, honorários e dados do mapa são **simulados**.
- Taxa da ART é **oficial** — Tabela CONFEA 2026.
- LGPD Lei 13.709/2018 — coleta apenas bairro + respostas, neste dispositivo.
- O TÁOK não substitui o CREA-CE, a SEUMA ou o Fortaleza em Mapas. Ele direciona para as fontes oficiais.

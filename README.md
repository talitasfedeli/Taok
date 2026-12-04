# TáOK

Regularizar uma obra em Fortaleza não precisa ser um labirinto. O TáOK mostra, de forma visual e gamificada, o que falta para uma obra ficar em dia — e transforma cada passo cumprido em progresso, moedas e conquistas.

**Site:** https://talitasfedeli.github.io/Taok/

## O que o TáOK faz

- **Check-up TáOK** — um diagnóstico rápido da obra, com nota de 0 a 100. Ao clicar em "Gerar diagnóstico", o usuário é levado direto para o check-up.

- **Mapa de Regularidade** — mapa de Fortaleza dentro da própria página, com bairros clicáveis, o percentual TáOK de cada um e quantos pontos faltam para o Mutirão de Regularização.

- **Calculadora de custos** — estima o custo da regularização, incluindo a taxa da Anotação de Responsabilidade Técnica (ART).

- **Verificação de selo** — confere se um selo TáOK é válido, pelo código do selo.

- **Solicitar proposta** — o usuário informa bairro, tipo de obra e urgência e recebe um protocolo de atendimento na tela.

- **Sinalização anônima e calculadora de risco** — canais para apontar obras irregulares e entender o risco de manter uma obra sem regularização.

## Como funciona o Check-up

A nota do Check-up TáOK soma três itens:

| Item | Pontos |
| --- | ---: |
| ART assinada | 40 |
| Alvará em dia | 35 |
| Engenheiro responsável | 25 |
| **Total** | **100** |

Para gerar o diagnóstico, o usuário escolhe o bairro da obra e autoriza o uso das respostas. Se faltar algum dos dois, a página avisa na hora o que falta, em vez de simplesmente não responder.

## Mapa de Regularidade

O mapa traz 37 bairros de Fortaleza. Os destaques da demonstração são:

| Bairro | % TáOK |
| --- | ---: |
| Meireles | 72% |
| Aldeota | 68% |
| Centro | 51% |
| Messejana | 38% |
| Parangaba | 29% |
| Barra do Ceará | 24% |

Messejana, por exemplo, está a 32 pontos do Mutirão de Regularização. Clicar em um bairro no mapa já seleciona esse bairro automaticamente no Check-up.

## Calculadora de ART

A calculadora usa a tabela de taxas da ART do sistema CONFEA/CREA para 2026:

| Valor do contrato | Taxa da ART |
| --- | ---: |
| Até R$ 15.000,00 | R$ 108,39 |
| Acima de R$ 15.000,00 | R$ 285,59 |

Exemplo: para um contrato de R$ 12.000,00, a taxa é de R$ 108,39. Somando o honorário de R$ 950,00, o total estimado é de **R$ 1.058,39**.

## Gamificação

Regularizar uma obra vira uma jornada, não uma pilha de formulários:

- **TáCoins e XP** — cada ação concluída rende moedas e experiência.

- **Nível e medalha** — uma barra de progresso no topo da página mostra a evolução do usuário, salva no próprio navegador.

- **Trilha de missões** — 5 missões sequenciais acompanham um caso completo de regularização, do primeiro documento ao selo.

- **Ranking de bairros** — os bairros disputam posição conforme o percentual TáOK avança.

- **Loja e resgate** — as TáCoins acumuladas podem ser trocadas por itens, com confirmação na tela ou aviso de quantas moedas ainda faltam.

Exemplo de selo válido para testar a verificação: `TAOK-2026-FOR-8841`.

## Tecnologias

- **Front-end:** `index.html` estático, com HTML, CSS e JavaScript na própria página. Ele calcula primeiro no navegador, para a demonstração nunca travar.

- **Back-end:** API em Python rodando como funções serverless na Vercel, usando apenas a biblioteca padrão do Python — sem pacotes externos para instalar.

- **Publicação:** repositório no GitHub integrado à Vercel, que faz o deploy automaticamente a cada commit.

## Estrutura do repositório

```text
.
├── index.html          # Página do TáOK
├── README.md           # Este arquivo
├── vercel.json         # Configuração de deploy na Vercel
├── requirements.txt    # Dependências Python (apenas biblioteca padrão)
└── api/
    ├── bairros.py      # 37 bairros, mapa e ranking
    ├── checkup.py      # Nota do Check-up TáOK
    ├── calculadora.py  # Taxa da ART e custo total
    ├── selo.py         # Verificação do selo TáOK
    ├── proposta.py     # Geração do protocolo de proposta
    └── risco.py        # Calculadora de risco
```

## API Python

Com o deploy na Vercel, cada arquivo em `api/` vira um endpoint que responde em JSON. A página confirma os cálculos nesses endpoints: quando a API responde, aparece "API Python online"; se não responder, o modo local assume e nada para.

| Endpoint | O que faz |
| --- | --- |
| `/api/bairros` | Lista os bairros, o mapa e o ranking |
| `/api/checkup` | Calcula a nota do Check-up (ART 40 + Alvará 35 + Engenheiro 25) |
| `/api/calculadora` | Calcula a taxa da ART e o custo total estimado |
| `/api/selo` | Verifica se um código de selo TáOK é válido |
| `/api/proposta` | Gera o protocolo da solicitação de proposta |
| `/api/risco` | Calcula o risco de uma obra irregular |

Teste rápido depois do deploy: abrir `https://seu-site.vercel.app/api/bairros` no navegador. Se aparecer um JSON com os bairros, a API está no ar.

## Como rodar

Para ver só a página, abra o `index.html` no navegador — o modo local funciona sem servidor.

Para rodar a versão completa, publique o repositório na Vercel:

1. Suba para a raiz do repositório o `index.html`, a pasta `api/` inteira, o `vercel.json`, o `requirements.txt` e este `README.md`.
2. Faça o commit. Com a integração GitHub + Vercel ativa, o deploy acontece sozinho.
3. Abra o endereço `.vercel.app` do projeto e teste o endpoint `/api/bairros`.
4. Recarregue a página com Ctrl+F5 para garantir que está vendo a versão nova.

## Links oficiais

- [SEUMA — Fortaleza Online](https://portal.seuma.fortaleza.ce.gov.br/fortalezaonline/portal/) — portal de serviços e licenciamento da Secretaria Municipal do Urbanismo e Meio Ambiente de Fortaleza.

## Limites atuais

Esta é uma versão de demonstração, preparada para apresentação do projeto:

- Nada fica salvo no servidor. Como a Vercel é serverless, cada chamada da API roda e termina, sem guardar dados.
- TáCoins, XP e o progresso do usuário ficam salvos apenas no navegador de quem está usando.
- Selos e protocolos gerados na demonstração servem para mostrar o fluxo, não substituem os documentos oficiais de regularização.

O próximo passo é ligar os mesmos endpoints a um banco de dados externo, para salvar check-ups, propostas e progresso de verdade.

## Autora

TáOK é um projeto de **Talita**, estudante de Engenharia Civil em Fortaleza, criado para aproximar quem constrói dos caminhos oficiais de regularização de obras na cidade.

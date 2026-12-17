> **Referência histórica de 11/11/2026.** Consulte `docs/PLANO_TESTES.md` e o README atuais para testes realmente executados e limites do exercício. Este documento não é um gate aprovado.

# Controle de versões — Atividade3-EdN

## Runtime das ações do CI · 17/12/2026

Checkout 7.0.1 e setup-python 6.3.0 executam em Node.js 24. O job usa Python 3.12 para executar a suíte de exercícios e documentação.

## 1.0.2 documental — limites da média escolar (17/12/2026)

- A calculadora lê as notas como decimais e aplica os limites ao valor calculado. O formato de saída segue com uma casa decimal.
- CT-03 e CT-04 cobrem médias exatas 5 e 7 e um caso em que a exibição arredondada cruza o limite.

## 1.0.1 documental — classificador de idade (01/12/2026)

- O classificador exige idade inteira a partir de zero e mantém as quatro faixas do enunciado. A leitura pelo terminal trata valores inválidos e fim da entrada com mensagem e código de saída 1.
- A suíte documentada em `docs/PLANO_TESTES.md` verifica as transições entre faixas, o valor zero e os casos inválidos.

**1.0.0 — 11/11/2026 — código `1785b33bb05e6e43ccd253f6f676e98092676c2f`**. Relato de inspeção, não de execução funcional.

| Arquivo | ID | Versão |
|---|---|---|
| [Projeto](../projeto/ESPECIFICACAO.md) | Atividade3-EdN-PROJ | 1.0.0 |
| [UML](../uml/README.md) | Atividade3-EdN-UML | 1.0.0 |
| [Testes](../testes/PLANO_DE_TESTES.md) | Atividade3-EdN-TST | 1.0.0 |

**Histórico:** v1.0.0 cria inventário individual e rastreabilidade de casos. MAJOR=entrada/saída incompatível, MINOR=novo exercício/fluxo, PATCH=correção editorial. Revisões exigem SHA e resultados reais.

## Reconciliação documental de 14/11/2026

Recuperada modelagem específica de cada script e UML, com indicação explícita de que a revisão anterior é histórica. Preservados código, fixtures e testes já aprovados da main. O CI vigente, e não a matriz histórica, comprova execução.

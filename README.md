# Atividade3-EdN — exercícios de Python

Exercícios de cálculo e classificação: área de circunferência, idade, IMC, temperatura, ano bissexto e comissão.

## Requisitos
Python 3.10+ e terminal local. Exercícios separados, não API/serviço em produção.

## Executar um exercício
```bash
python areaDeCircunferencia.py
```

**Outros scripts:** `calculadoraIMC.py`, `classificadorDeIdade.py`, `conversorTemperatura.py`, `verificadorAnoBissexto.py`, `calculadoraComissao.py` e `calculadoraMedia.py`.

## Executar testes de comportamento
```bash
python -m unittest discover -s tests -v
```

Os testes exercitam área, idade, IMC, temperatura, anos bissextos e média escolar. A suíte cobre regras de cálculo e classificação, entradas inválidas e execução de scripts pelo terminal.

## Regras e casos testados

- **Área de círculo:** saída `A=12.5664` para raio 2, com **quatro casas decimais** conforme o enunciado; raio negativo e valores não finitos são rejeitados.
- **Idade:** a partir de zero, as faixas são Criança (0–12), Adolescente (13–17), Adulto (18–59) e Idoso (60 ou mais). Entrada negativa, fracionária, vazia ou não numérica encerra o exercício com código 1 e uma mensagem de erro.
- **IMC:** altura zero/negativa e peso inválido deixam de causar divisão por zero ou resultado sem sentido. As quatro faixas são testadas em seus limites; o exercício não substitui orientação clínica.
- **Ano bissexto:** considera a exceção dos séculos (1900 não, 2000 sim) e rejeita anos não positivos.
- **Média escolar:** usa aritmética decimal para decidir aprovação, exame e reprovação pelos valores calculados. A saída mostra uma casa decimal.

## Navegação
[Requisitos](docs/REQUISITOS.md), [estrutura](docs/ARQUITETURA.md), [UML](docs/UML.puml), [plano de testes](docs/PLANO_TESTES.md) e [guia de IA](AGENTS.md).

---

## Enunciados originais

## Atividade Prática 03
### 1- Área da circunferência


A fórmula para calcular a área de uma circunferência é: área = π ×raio2. Considerando para
este problema que π = 3.14159265: 

• Efetue o cálculo da área, elevando o valor de raio ao quadrado e multiplicando por π. 

Entrada: A entrada contém um valor de ponto flutuante (dupla precisão), no caso, a variável
raio.
Saída: Apresente a mensagem "A=" seguido pelo valor da variável area, conforme exemplo
abaixo, com 4 casas após o ponto decimal.




### 2- Classificador de Idade


Crie um programa que solicite a idade do usuário e classifique-o
em uma das seguintes categorias:

Criança (0-12 anos),

Adolescente (13-17 anos),

Adulto (18-59 anos)

Idoso (60 anos ou mais).




### 3- Calculadora de IMC


Desenvolva um programa que calcule o Índice de Massa Corporal (IMC) de uma pessoa.
O programa deve solicitar o peso (em kg) e a altura (em metros) do usuário,
calcular o IMC e fornecer a classificação de acordo com a tabela padrão de IMC.


< 18.5: classificacao = "Abaixo do peso" 

< 25: classificacao = "Peso normal"

 < 30: classificacao = "Sobrepeso"

 Para os demais cenários: classificacao = "Obeso"




### 4- Conversor de Temperatura 

Crie um programa que converta temperaturas entre Celsius, Fahrenheit e Kelvin. 

O usuário deve informar a temperatura, a unidade de origem e a unidade para qual deseja converter.




### 5- Verificador de Ano Bissexto


Faça um programa que determine se um ano inserido pelo usuário é bissexto ou não.

Um ano é bissexto se for divisível por 4, exceto anos centenários (divisíveis por 100) que não são divisíveis por 400.




### 6- Calculadora de Comissão


Faça um programa que leia o nome de um vendedor, o seu salário fixo e o total de vendas
efetuadas por ele no mês (em dinheiro). Sabendo que este vendedor ganha 15% de comissão
sobre suas vendas efetuadas, informar o total a receber no final do mês, com duas casas decimais. 

Entrada: O arquivo de entrada contém um texto (primeiro nome do vendedor) e 2 valores de
dupla precisão (double) com duas casas decimais, representando o salário fixo do vendedor e
montante total das vendas efetuadas por este vendedor, respectivamente. 

Saída: Imprima o total que o funcionário deverá receber, conforme exemplo fornecido.




### 7- Calculadora da Média


Faça um programa que leia quatro números (N1, N2, N3, N4), cada um deles com uma casa decimal, correspondente às quatro notas de um aluno. Calcule a média com pesos 2, 3, 4 e 1, respectivamente, para cada uma destas notas e mostre esta média acompanhada pela mensagem "Media: ". 

Se esta média for maior ou igual a 7.0, imprima a mensagem "Aluno aprovado.". Se a média calculada for inferior a 5.0, imprima a mensagem "Aluno reprovado.". Se a média calculada for um valor entre 5.0 e 6.9, inclusive estas, o programa deve imprimir a mensagem "Aluno em exame.".

 No caso do aluno estar em exame, leia um valor correspondente à nota do exame obtida pelo aluno. Imprima então a mensagem "Nota do exame: " acompanhada pela nota digitada. Recalcule a média (some a pontuação do exame com a média anteriormente calculada e divida por 2). e imprima a mensagem "Aluno aprovado." (caso a média final seja 5.0 ou mais) ou "Aluno reprovado.", (caso a média tenha ficado 4.9 ou menos). 

Para estes dois casos
(aprovado ou reprovado após ter pego exame) apresente na última linha uma mensagem "Media
final: " seguido da média final para esse aluno.


Entrada: A entrada contém quatro números de ponto flutuante correspondentes às notas dos alunos.


Saída: Todas as respostas devem ser apresentadas com uma casa decimal. As mensagens devem ser impressas conforme a descrição do problema. Não esqueça de imprimir o enter após o final de cada linha, caso contrário obterá "Presentation Error".

## Documentação específica da atividade

[Especificação dos scripts](docs/projeto/ESPECIFICACAO.md) · [Casos de teste históricos](docs/testes/PLANO_DE_TESTES.md) · [UML do exercício](docs/uml/README.md) · [Histórico](docs/controle/VERSIONAMENTO.md).

Os documentos de modelagem referenciam a revisão original. Os testes automatizados atuais e suas limitações constam no plano vigente e nas execuções do GitHub Actions.

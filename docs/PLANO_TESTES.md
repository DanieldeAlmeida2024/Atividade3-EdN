# Plano de testes

CT-01 Documentação e arquivos presentes.
CT-02 Compilação sintática dos .py via ast.parse.
CT-03 Testar exemplos do enunciado de cada exercício.
CT-04 Exercitar entradas inválidas e casos-limite quando aplicáveis.

Execute `python -m unittest discover -s tests -v`.

O classificador de idade cobre CT-03 e CT-04 com testes de terminal para 0, 12, 13, 17, 18, 59 e 60 anos. Os testes também confirmam que idade negativa, texto, fração, linha vazia e fim de entrada retornam código 1 com uma mensagem de erro. A função de classificação tem teste próprio para entradas fora do domínio.

Os testes de terminal da média cobrem aprovação direta com média exata 7, exame com média exata 5 e aprovação com média final exata 5. Também confirmam que uma média de 6,99 leva ao exame, apesar da exibição de 7,0.

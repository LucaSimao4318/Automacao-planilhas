# Automação de planilhas em Python

Projeto prático do plano de estudos de cibersegurança — feito em versões
pequenas e publicado no GitHub, uma por sessão de sábado.

## O que faz (v1)

Lê um arquivo CSV de pessoal de exemplo, valida cada linha e imprime um
relatório simples. É o tipo de tarefa real de um analista júnior e de um
freela de suporte e dados: receber uma planilha, conferir se os dados estão
certos e resumir o que tem nela.

As checagens da v1 são:

- DISP tem que ser um dos códigos válidos: DST, DBQ, APS, LTS ou AS.
  Qualquer outro valor é um erro.
- Nome, OM e posto não podem estar vazios. Se estiverem, é um erro.
- Nome repetido é um aviso (pode ser a mesma pessoa duas vezes por engano).

Depois das checagens, o relatório mostra a contagem por OM e por DISP,
o total de linhas lidas e quantos erros e avisos foram encontrados.

## Como rodar

Entre na pasta do projeto e rode:

```bash
python automacao.py
```

Precisa só do Python 3 instalado, sem nenhuma biblioteca extra.
Roda até num PC simples — não precisa de máquina forte.

## Exemplo de saída

```
=== Automação de planilhas — v1 ===
Lendo: pessoal-exemplo.csv

Erros e avisos:
  ERRO: linha 9: DISP inválido (XYZ)
  ERRO: linha 10: posto vazio
  ERRO: linha 11: nome vazio
  AVISO: linha 8: nome duplicado (Ana Souza)

Por OM:
  Alfa: 4
  Beta: 3
  Gama: 3

Por DISP:
  APS: 2
  AS: 1
  DBQ: 2
  DST: 3
  LTS: 1
  XYZ: 1

Total de linhas lidas: 10
Erros encontrados: 3
Avisos encontrados: 1
```

Os erros e o aviso acima são de propósito: o arquivo de exemplo foi
montado com esses casos para mostrar que a validação funciona.

## O que aprendi (v1)

- Ler arquivos CSV em Python (`csv.DictReader`)
- Limpar os campos antes de conferir (`strip`, `upper`)
- Guardar o que já vi para achar duplicado (`set`)
- Contar por categoria com dicionário (`dict.get`)
- Separar erro de aviso e mostrar um resumo no final

## Próximas versões

- **v2:** exportar o resumo para um relatório em arquivo `.md`
- **v3:** conferir as datas de DST com a data de hoje e sinalizar as vencidas
- **v4:** ler um `.xlsx` de verdade com openpyxl — opcional, mais pra frente

## Regras do projeto

- Só uso dados de exemplo, criados por mim. Nunca dados reais de pessoal.
- Um commit por sessão de sábado, com mensagem clara
  (ex.: `v1 - valida CSV e mostra relatório`).
- Se travar em algo, anoto o erro e a solução aqui — isso mostra método.

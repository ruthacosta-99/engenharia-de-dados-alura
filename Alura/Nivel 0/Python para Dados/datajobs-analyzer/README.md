# 📊 DataJobs Analyzer

Projeto desenvolvido para praticar e consolidar fundamentos de Python por meio da análise de um conjunto fictício de vagas da área de Dados.

O programa utiliza uma lista de dicionários contendo informações sobre vagas e permite gerar um resumo dos dados, analisar tecnologias requisitadas e realizar buscas utilizando diferentes filtros.

## 🎯 Objetivo

O principal objetivo do projeto foi praticar a manipulação de estruturas de dados em Python, especialmente listas e dicionários, aplicando os conceitos estudados em um problema mais próximo de uma situação real.

Durante o desenvolvimento, foram trabalhados conceitos como:

- Listas e dicionários
- Listas de dicionários
- Estruturas condicionais (`if`, `elif` e `else`)
- Laços de repetição (`for` e `while`)
- Laços aninhados
- Contadores e acumuladores
- Manipulação de strings
- Busca e filtragem de dados
- Cálculo de médias e porcentagens
- Identificação de maiores e menores valores
- Contagem de ocorrências utilizando dicionários

## 🗂️ Estrutura dos dados

As vagas são armazenadas em uma lista de dicionários. Cada vaga possui informações como:

- Empresa
- Cargo
- Salário
- Tecnologias
- Modalidade
- Número de candidatos

Exemplo:

```python
{
    "empresa": "DataFlow",
    "cargo": "Engenheiro de Dados Jr",
    "salario": 4200,
    "tecnologias": ["Python", "SQL", "AWS"],
    "remoto": True,
    "candidatos": 87
}
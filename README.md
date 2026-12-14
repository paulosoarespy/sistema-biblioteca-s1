# Sistema Simplificado de Biblioteca

Sistema em Python, executado no terminal, que administra um pequeno catálogo de livros: lista o acervo com a situação de cada título, pesquisa por título e registra empréstimos e devoluções.

Sistema criado no **1º semestre** da matéria de **Introdução à Programação** (Prof. João Paulo Folador) da graduação em Inteligência Artificial da **Universidade Federal do Triângulo Mineiro (UFTM)**. Atividade Avaliativa 03, Tema 8 (2026).

## Como rodar

Precisa só do Python 3, sem bibliotecas externas.

```bash
python biblioteca.py
```

## Funcionalidades

| Opção | O que faz |
|---|---|
| 1. Listar livros | Mostra o catálogo numerado com a situação de cada livro (Disponível ou Emprestado) |
| 2. Pegar livro emprestado | Mostra os disponíveis e registra o empréstimo |
| 3. Devolver livro | Mostra os emprestados e registra a devolução |
| 4. Pesquisar livro | Busca por parte do título, sem diferenciar maiúsculas e minúsculas |
| 5. Sair | Pede confirmação e encerra |

Em qualquer pergunta, `0` volta ao menu principal.

## Conceitos usados

- **Listas paralelas:** `titulos` (nomes dos livros) e `estado` (`True` = disponível, `False` = emprestado), ligadas pela mesma posição.
- **Repetição:** `while True` mantém o menu ativo; `for` percorre o catálogo para listar, filtrar, validar e pesquisar.
- **Condicionais:** menu com `if/elif/else`, bloqueio de empréstimo ou devolução duplicados e validação de entradas inválidas.
- **Funções:** `pausar()`, `mostrar_livro(i)`, `listar_livros()`, `ler_numero_livro(mensagem)` e `pesquisar_livro(termo)`.

## Situações de teste

| Situação | Entrada | Resultado esperado |
|---|---|---|
| Empréstimo válido | Opção 2, livro 3 | "Você emprestou 'O Guia do Mestre Programador'." |
| Pesquisa por parte do título | Opção 4, "algoritmos" | 3 livros encontrados |
| Entrada não numérica | Opção 2, "abc" | "Número inválido. Digite um número da lista." |
| Número fora do catálogo | Opção 3, "99" | "Número inválido. Digite um número da lista." |
| Empréstimo duplicado | Opção 2, livro 3 de novo | "Esse livro já está emprestado." |
| Pesquisa sem resultado | Opção 4, "xyz" | "Nenhum livro encontrado." |
| Opção inexistente | "9" no menu | "Opção inválida. Tente novamente." |

O relatório completo está em [`docs/relatorio.pdf`](docs/relatorio.pdf).

## Autores

- Paulo Henrique Soares
- Cristopher Rômulo Pires
- Otávio Morais Herédia

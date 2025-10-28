# Simulador de Banco em Python

## Descrição
Projeto em Python que simula um sistema bancário com **cadastro de usuários, login, depósito, saque e consulta de saldo**.
Os dados dos usuários são armazenados em um arquivo JSON (`users.json`), garantindo que os registros não se percam entre as execuções do programa.

Esse projeto foi desenvolvido durante a graduação em Análise de Dados no Claretiano, com foco em **lógica, programação orientada a objetos e manipulação de dados**.

## Funcionalidades
- Cadastro de usuário com verificação de nome e confirmação de senha
- Login de usuário existente
- Depósito de valores
- Saque de valores conforme saldo
- Consulta de saldo
- Persistência de dados em arquivo JSON
- Menu interativo no terminal para navegação das operações
- Mensagens de erro claras e instruções ao usuário
- Logout com contagem regressiva de retorno ao menu inicial

## Tecnologias Utilizadas
- Python 3.13.7
- Estruturas de controle (`if`, `while`, `try/except`)
- Funções para modularização
- Manipulação de arquivos (`JSON`) para persistência de dados
- Bibliotecas padrão: `os`, `time`, `json`

## Como Executar
1. Clone o repositório:
```bash
git clone https://github.com/pedrozin5/simulador_banco.git
```

2. Navegue até a pasta do projeto: 
```bash
cd simulador_banco
```

3. Execute o script principal:
```bash
python banco.py
```

4. Siga as instruções do menu interativo no terminal.

## Possíveis melhorias futuras
- Implementar autenticação mais segura
- Adicionar histórico de transações mais detalhado
- Criar interface gráfica simples
- Expandir para múltiplos tipos de contas ou funcionalidades bancárias adicionais.

## Autor
Pedro Henrique de Almeida Cara
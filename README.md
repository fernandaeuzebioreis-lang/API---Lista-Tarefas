# API Lista de Tarefas

API simples para gerenciar uma lista de tarefas, feita com Python e Flask. Permite listar, criar, concluir e remover tarefas, e conta com testes automatizados em pytest. Projeto de estudo para praticar back-end e testes de software.

## Tecnologias

- Python
- Flask
- pytest

## Como rodar

1. Clone o repositório e entre na pasta:

```
git clone https://github.com/fernandaeuzebioreis-lang/API---Lista-Tarefas.git
cd API---Lista-Tarefas
```

2. Crie e ative o ambiente virtual (Windows):

```
python -m venv venv
venv\Scripts\activate
```

3. Instale as dependências:

```
pip install flask pytest
```

4. Inicie o servidor:

```
flask run --debug
```

A API fica disponível em `http://127.0.0.1:5000`.

## Rotas

| Método | Rota | O que faz |
|--------|------|-----------|
| GET | `/tarefas` | Lista todas as tarefas |
| POST | `/tarefas` | Cria uma tarefa nova (envie `{"titulo": "..."}`) |
| PUT | `/tarefas/<id>` | Marca a tarefa como feita |
| DELETE | `/tarefas/<id>` | Remove a tarefa |

Quando o id não existe, o PUT e o DELETE devolvem o status `404` com uma mensagem de erro.

Exemplo de tarefa:

```json
{"id": 1, "titulo": "Estudar Python", "feita": false}
```

## Testes

Para rodar os testes automatizados:

```
pytest
```

Os testes verificam:

- a listagem de tarefas (status `200`)
- a criação de uma tarefa (status `201` e título correto)
- que os ids continuam únicos depois de remover uma tarefa

## Aprendizados

- **Bug encontrado com teste:** ao remover uma tarefa e criar outra, o id ficava repetido, porque ele era calculado com `len(tarefas) + 1`. Escrevi um teste que reproduziu o problema e corrigi usando `max()` para pegar o maior id existente e somar 1.
- **Ambiente virtual:** é preciso ativar o `venv` a cada terminal novo, senão o comando `flask` não é reconhecido.
- **Python vs JSON:** em Python os booleanos são `True` e `False`, e o `jsonify` converte para `true` e `false`.
- **Testes passando nem sempre provam que está tudo certo:** um teste pode passar só porque o código quebrou antes de chegar ao ponto verificado.
- **`.gitignore`:** arquivos como `__pycache__` e `venv` não devem ir para o GitHub.

## Limitações e próximos passos

- As tarefas ficam guardadas só na memória e voltam ao início quando o servidor reinicia.
- Próximos passos: validar o POST sem título (devolver `400`), guardar as tarefas em um banco de dados e criar uma página HTML para usar a API.
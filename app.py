from flask import Flask, jsonify, request    # 1. trazer o Flask para o seu código
app = Flask(__name__)                          # 2. criar o seu aplicativo

@app.route("/")                                # 3. "quando abrirem o endereço /..."
def home():
    return "Minha lista de tarefas"             # 4....responda com esta mensagem
 
tarefas = [
{"id": 1, "titulo": "Estudar Python", "feita": False},
{"id": 2, "titulo": "Caminhar", "feita": True},
]



@app.route("/tarefas")
def listar_tarefas():
   return jsonify(tarefas)

@app.route("/tarefas", methods=["POST"])
def adicionar_tarefa():
    dados = request.get_json()
    nova = {
        "id": max([tarefa["id"] for tarefa in tarefas ], default=0) + 1,
        "titulo": dados["titulo"],
        "feita": False
    }

    
    tarefas.append(nova)
    return jsonify(nova), 201

@app.route("/tarefas/<int:tarefa_id>", methods=["PUT"])
def concluir_tarefa(tarefa_id):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefa["feita"] = True
            return jsonify(tarefa)
    return jsonify({"erro": "Tarefa não encontrada"}), 404 

@app.route("/tarefas/<int:tarefa_id>", methods=["DELETE"])
def remover_tarefa(tarefa_id):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefas.remove(tarefa)
            return jsonify({"mensagem": "Tarefa removida"})
    return jsonify({"erro": "Tarefa não encontrada"}), 404    
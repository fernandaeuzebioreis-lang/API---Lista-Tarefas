from app import app

def test_listar_tarefas():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas")
    assert resposta.status_code == 200

def test_adicionar_tarefa():
    cliente = app.test_client()
    resposta = cliente.post("/tarefas", json={"titulo": "Estudar Flask"})
    assert resposta.status_code == 201
    assert resposta.get_json()["titulo"] == "Estudar Flask"    

def test_ids_unicos_apos_remover():
    cliente = app.test_client()
    cliente.delete("/tarefas/1")
    cliente.post("/tarefas", json={"titulo": "Nova tarefa"})
    lista = cliente.get("/tarefas").get_json()
    ids = [tarefa["id"] for tarefa in lista]
    assert len(ids) == len(set(ids))    
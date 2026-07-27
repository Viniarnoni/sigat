import json
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

ativos = client.get("/api/v1/ativos/").json()
a = ativos[0]
r = client.post("/api/v1/manutencao/", json={"ativo_id": a["id"], "titulo": "T", "prioridade": "MEDIA"})
assert r.status_code == 200, r.text
os = r.json()
st1 = [x for x in client.get("/api/v1/ativos/").json() if x["id"] == a["id"]][0]["status"]
print("after open:", st1)
assert st1 == "MANUTENCAO"
r2 = client.patch(f"/api/v1/manutencao/{os['id']}/status", json={"status": "CONCLUIDA", "solucao": "x"})
assert r2.status_code == 200, r2.text
st2 = [x for x in client.get("/api/v1/ativos/").json() if x["id"] == a["id"]][0]["status"]
os2 = client.get(f"/api/v1/manutencao/{os['id']}").json()
print("after close OS=", os2["status"], "ativo=", st2)
assert os2["status"] == "CONCLUIDA"
assert st2 == "EM_USO", f"got {st2}"
client.delete(f"/api/v1/manutencao/{os['id']}")
print("in-process OK")

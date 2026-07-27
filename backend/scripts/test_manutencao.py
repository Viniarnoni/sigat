import json
import urllib.request

base = "http://127.0.0.1:8000"
v = json.loads(urllib.request.urlopen(f"{base}/version").read())
print("version:", v["backend"])
ativos = json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/").read())
a = ativos[0]
req = urllib.request.Request(
    f"{base}/api/v1/manutencao/",
    data=json.dumps({"ativo_id": a["id"], "titulo": "Teste OS", "prioridade": "MEDIA"}).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
os = json.loads(urllib.request.urlopen(req).read())
print("os criada:", os["id"], os["status"])
st = [x for x in json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/").read()) if x["id"] == a["id"]][0]["status"]
print("ativo apos abrir:", st)
assert st == "MANUTENCAO", f"esperado MANUTENCAO, got {st}"
req2 = urllib.request.Request(
    f"{base}/api/v1/manutencao/{os['id']}/status",
    data=json.dumps({"status": "CONCLUIDA", "solucao": "ok"}).encode(),
    headers={"Content-Type": "application/json"},
    method="PATCH",
)
urllib.request.urlopen(req2)
st2 = [x for x in json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/").read()) if x["id"] == a["id"]][0]["status"]
os2 = json.loads(urllib.request.urlopen(f"{base}/api/v1/manutencao/{os['id']}").read())
print("ativo apos concluir:", st2, "| OS:", os2["status"])
assert os2["status"] == "CONCLUIDA", "OS deveria estar CONCLUIDA"
assert st2 == "EM_USO", f"esperado EM_USO, got {st2}"
urllib.request.urlopen(urllib.request.Request(f"{base}/api/v1/manutencao/{os['id']}", method="DELETE"))
print("fluxo OK")

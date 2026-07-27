import json
import urllib.request

base = "http://127.0.0.1:8000"
ativos = json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/").read())
a = ativos[0]
print("ativo antes", a["id"], a["status"])

req = urllib.request.Request(
    f"{base}/api/v1/manutencao/",
    data=json.dumps({"ativo_id": a["id"], "titulo": "dbg2", "prioridade": "MEDIA"}).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
os = json.loads(urllib.request.urlopen(req).read())
print("os criada", os["id"])

st1 = [x for x in json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/").read()) if x["id"] == a["id"]][0]["status"]
print("apos abrir", st1)

req2 = urllib.request.Request(
    f"{base}/api/v1/manutencao/{os['id']}/status",
    data=json.dumps({"status": "CONCLUIDA", "solucao": "x"}).encode(),
    headers={"Content-Type": "application/json"},
    method="PATCH",
)
resp = urllib.request.urlopen(req2)
updated = json.loads(resp.read())
print("patch retornou OS status", updated["status"])

st2 = [x for x in json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/").read()) if x["id"] == a["id"]][0]["status"]
print("apos concluir ativo list", st2)

# check historico for status changes
hist = json.loads(urllib.request.urlopen(f"{base}/api/v1/ativos/{a['id']}/historico").read())
print("ultimos historico status:", [h for h in hist if h["campo"] == "status"][:3])

urllib.request.urlopen(urllib.request.Request(f"{base}/api/v1/manutencao/{os['id']}", method="DELETE"))

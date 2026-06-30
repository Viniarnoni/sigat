import os

print("\n--- APLICANDO CORREÇÃO CIRÚRGICA DE SCHEMAS ---")

schema_path = os.path.join("app", "schemas", "estoque.py")
if os.path.exists(schema_path):
    with open(schema_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Limpa linhas antigas ou malformadas que contenham EstoqueUpdate para evitar duplicidade
    lines = content.splitlines()
    clean_lines = [line for line in lines if "EstoqueUpdate" not in line or "class" not in line]
    content = "\n".join(clean_lines)
    
    # Injeta a classe limpa e garante as importações do Pydantic e Typing
    content += """

# Injeção automática da classe ausente
from pydantic import BaseModel
from typing import Optional

class EstoqueUpdate(BaseModel):
    quantidade: Optional[int] = None
    quantidade_minima: Optional[int] = None
    localizacao: Optional[str] = None
"""
    with open(schema_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("-> Arquivo 'app/schemas/estoque.py' corrigido com sucesso!")

print("\n--- DIAGNÓSTICO DA SENHA DO POSTGRES ---")
env_path = ".env"
config_path = os.path.join("app", "core", "config.py")

if os.path.exists(env_path):
    print(f"\n[!] Arquivo '{env_path}' encontrado. Verifique as credenciais abaixo:")
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            if any(k in line.upper() for k in ["DATABASE", "PASSWORD", "DB_"]):
                print(f"   {line.strip()}")

if os.path.exists(config_path):
    print(f"\n[!] Arquivo '{config_path}' encontrado. Verifique se há senhas fixas aqui:")
    with open(config_path, "r", encoding="utf-8") as f:
        for line in f:
            if any(k in line for k in ["DATABASE_URL", "POSTGRES_PASSWORD", "settings"]):
                if "=" in line or "str" in line:
                    print(f"   {line.strip()}")

print("\n------------------------------------------------------------------")
print("Pronto! O erro de importação foi mitigado.")
print("Agora, ajuste a senha exibida acima para a senha real do seu PostgreSQL local.")
print("------------------------------------------------------------------")
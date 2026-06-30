import os

print("\n--- INICIANDO AJUSTE ESTRUTURAL FINAL ---")

# 1. Resolver o KeyError: 'url' no Alembic vinculando o motor do App ao env.py
env_path = os.path.join("app", "migrations", "env.py")
if os.path.exists(env_path):
    with open(env_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    inject_str = '\nfrom app.core.database import engine\nconfig.set_main_option("sqlalchemy.url", str(engine.url))\n'
    if 'config.set_main_option("sqlalchemy.url"' not in content:
        content = content.replace("target_metadata = Base.metadata", "target_metadata = Base.metadata" + inject_str)
        with open(env_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("-> Conexão dinâmica injetada no Alembic (env.py).")

# 2. Criar a classe EstoqueUpdate ausente em app/schemas/estoque.py
schema_path = os.path.join("app", "schemas", "estoque.py")
if os.path.exists(schema_path):
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_content = f.read()
    
    if "EstoqueUpdate" not in schema_content:
        # Garante a importação do Optional
        if "from typing import" in schema_content:
            if "Optional" not in schema_content:
                schema_content = schema_content.replace("from typing import", "from typing import Optional, ")
        else:
            schema_content = "from typing import Optional\n" + schema_content
            
        # Adiciona a classe de atualização padrão de forma segura no final do arquivo
        update_class = """

class EstoqueUpdate(BaseModel):
    quantidade: Optional[int] = None
    quantidade_minima: Optional[int] = None
    localizacao: Optional[str] = None
"""
        schema_content += update_class
        with open(schema_path, "w", encoding="utf-8") as f:
            f.write(schema_content)
        print("-> Classe 'EstoqueUpdate' adicionada com sucesso em schemas.")

print("--- AJUSTES CONCLUÍDOS COM SUCESSO! ---")
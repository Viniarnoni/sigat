import os
import re
import sys

print("\n--- INICIANDO AUTO-REPARO DO PROJETO ---")

base_import = None
models_dir = os.path.join("app", "models")

# 1. Varre os modelos originais para descobrir de onde eles importavam o Base
if os.path.exists(models_dir):
    for filename in os.listdir(models_dir):
        if filename.endswith(".py") and filename != "__init__.py" and filename != "estoque.py":
            filepath = os.path.join(models_dir, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    for line in f:
                        if "import" in line and "Base" in line and ("app" in line or "db" in line):
                            base_import = line.strip()
                            break
            except Exception:
                pass
        if base_import:
            break

# 2. Se não achou na pasta models, procura em qualquer arquivo estrutural da pasta app
if not base_import:
    for root, dirs, files in os.walk("app"):
        for file in files:
            if file.endswith(".py") and file != "__init__.py" and "migration" not in root:
                try:
                    with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                        for line in f:
                            if "import" in line and "Base" in line and "app" in line:
                                base_import = line.strip()
                                break
                except Exception:
                    pass
            if base_import:
                break
        if base_import:
            break

if not base_import:
    print("Aviso: Não foi possível mapear o Base dos arquivos originais. Usando padrão.")
    base_import = "from app.database import Base"
else:
    print(f"Sucesso! Identificado que seu projeto usa: '{base_import}'")

# 3. Corrigir o arquivo app/migrations/env.py
env_path = os.path.join("app", "migrations", "env.py")
if os.path.exists(env_path):
    with open(env_path, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(r"from app\.database import Base", base_import, content)
    path_fix = 'import sys\nimport os\nsys.path.insert(0, "C:\\\\sigat\\\\backend")\n'
    if "sys.path.insert" not in content[:150]:
        content = path_fix + content
    with open(env_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("-> Arquivo app/migrations/env.py atualizado.")

# 4. Corrigir o arquivo app/models/__init__.py
models_init_path = os.path.join("app", "models", "__init__.py")
if os.path.exists(models_init_path):
    with open(models_init_path, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(r"from app\.database import Base", base_import, content)
    path_fix = 'import sys\nimport os\nsys.path.insert(0, "C:\\\\sigat\\\\backend")\n'
    if "sys.path.insert" not in content[:150]:
        content = path_fix + content
    with open(models_init_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("-> Arquivo app/models/__init__.py atualizado.")

print("--- AUTO-REPARO CONCLUÍDO ---")
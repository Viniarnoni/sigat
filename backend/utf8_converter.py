import os

print("\n--- CORRIGINDO CODIFICAÇÃO PARA UTF-8 ---")

for root, dirs, files in os.walk("app"):
    for file in files:
        if file.endswith(".py"):
            filepath = os.path.join(root, file)
            try:
                # Tenta ler como UTF-8 puro
                with open(filepath, "r", encoding="utf-8") as f:
                    f.read()
            except UnicodeDecodeError:
                # Se falhar, significa que o PowerShell salvou como ANSI (cp1252). Vamos corrigir!
                print(f"-> Convertendo para UTF-8: {filepath}")
                with open(filepath, "r", encoding="cp1252", errors="ignore") as f:
                    content = f.read()
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)

print("--- CONVERSÃO CONCLUÍDA! ---")
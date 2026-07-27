import csv
import io
from fastapi.responses import StreamingResponse


def gerar_csv(linhas: list[dict], nome_arquivo: str) -> StreamingResponse:
    buffer = io.StringIO()
    if linhas:
        writer = csv.DictWriter(buffer, fieldnames=linhas[0].keys())
        writer.writeheader()
        writer.writerows(linhas)
    conteudo = "\ufeff" + buffer.getvalue()
    return StreamingResponse(
        iter([conteudo]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{nome_arquivo}"'},
    )

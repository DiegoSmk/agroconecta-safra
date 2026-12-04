"""Relatório diário consolidado por talhão."""

from collections import defaultdict

from .alertas import gerar_alerta
from .leitura_sensores import Leitura, media_umidade


def resumo_por_talhao(leituras: list[Leitura]) -> dict[str, dict]:
    """Consolida as leituras do dia em uma linha de resumo por talhão."""
    grupos: dict[str, list[Leitura]] = defaultdict(list)
    for leitura in leituras:
        grupos[leitura.talhao].append(leitura)

    resumo: dict[str, dict] = {}
    for talhao, grupo in grupos.items():
        ultima = gerar_alerta(grupo[-1])
        resumo[talhao] = {
            "leituras": len(grupo),
            "umidade_media": media_umidade(grupo),
            "estado": ultima.estado,
            "recomendacao": ultima.recomendacao,
        }
    return resumo


def formatar_relatorio(leituras: list[Leitura]) -> str:
    """Texto simples para envio ao gestor rural."""
    if not leituras:
        return "Nenhuma leitura recebida no período."

    linhas = ["Relatório diário - AgroConecta Safra", ""]
    for talhao, dados in sorted(resumo_por_talhao(leituras).items()):
        linhas.append(f"Talhão: {talhao}")
        linhas.append(f"  Leituras: {dados['leituras']}")
        linhas.append(f"  Umidade média: {dados['umidade_media']}%")
        linhas.append(f"  Estado: {dados['estado']}")
        linhas.append(f"  Ação: {dados['recomendacao']}")
        linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"

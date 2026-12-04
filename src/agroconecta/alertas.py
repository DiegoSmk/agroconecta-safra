"""Classificação do estado do talhão e geração de alertas de irrigação."""

from dataclasses import dataclass

from .leitura_sensores import Leitura

LIMIAR_CRITICO = 25.0
LIMIAR_ATENCAO = 40.0

NORMAL = "normal"
ATENCAO = "atencao"
CRITICO = "critico"


@dataclass(frozen=True)
class Alerta:
    talhao: str
    umidade: float
    estado: str
    recomendacao: str

    @property
    def exige_acao(self) -> bool:
        return self.estado == CRITICO


RECOMENDACOES = {
    CRITICO: "Irrigar o talhão nas próximas 12 horas.",
    ATENCAO: "Acompanhar a umidade e preparar a irrigação.",
    NORMAL: "Manter a rotina de irrigação.",
}


def classificar(leitura: Leitura) -> str:
    if leitura.umidade < LIMIAR_CRITICO:
        return CRITICO
    if leitura.umidade < LIMIAR_ATENCAO:
        return ATENCAO
    return NORMAL


def gerar_alerta(leitura: Leitura) -> Alerta:
    estado = classificar(leitura)
    return Alerta(
        talhao=leitura.talhao,
        umidade=leitura.umidade,
        estado=estado,
        recomendacao=RECOMENDACOES[estado],
    )


def alertas_que_exigem_acao(leituras: list[Leitura]) -> list[Alerta]:
    alertas = [gerar_alerta(leitura) for leitura in leituras]
    return [alerta for alerta in alertas if alerta.exige_acao]

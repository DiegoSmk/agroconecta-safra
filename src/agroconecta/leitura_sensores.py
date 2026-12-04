"""Leitura e normalização dos dados enviados pelos sensores de campo."""

from dataclasses import dataclass

UMIDADE_MINIMA = 0.0
UMIDADE_MAXIMA = 100.0


class LeituraInvalida(ValueError):
    """Levantada quando a leitura não representa um estado possível do solo."""


@dataclass(frozen=True)
class Leitura:
    talhao: str
    umidade: float
    temperatura: float

    def __post_init__(self) -> None:
        if not self.talhao.strip():
            raise LeituraInvalida("o talhão precisa ser identificado")
        if not UMIDADE_MINIMA <= self.umidade <= UMIDADE_MAXIMA:
            raise LeituraInvalida(
                f"umidade {self.umidade} fora da faixa "
                f"{UMIDADE_MINIMA} a {UMIDADE_MAXIMA}"
            )


def normalizar_umidade(valor: float) -> float:
    """Arredonda a umidade para duas casas e valida a faixa aceita."""
    if not UMIDADE_MINIMA <= valor <= UMIDADE_MAXIMA:
        raise LeituraInvalida(f"umidade {valor} fora da faixa aceita")
    return round(valor, 2)


def media_umidade(leituras: list[Leitura]) -> float:
    """Umidade média de um conjunto de leituras do mesmo talhão."""
    if not leituras:
        raise ValueError("é preciso pelo menos uma leitura")
    total = sum(leitura.umidade for leitura in leituras)
    return round(total / len(leituras), 2)

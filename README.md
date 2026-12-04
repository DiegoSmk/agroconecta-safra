# AgroConecta Safra

Artefatos do projeto de software para monitoramento agrícola com sensores de campo.
O sistema recebe leituras de umidade e temperatura dos talhões, normaliza os dados e
gera alertas de irrigação para os gestores rurais.

## Integrantes

- Diego Pena de Souza — matrícula 2024112512

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| `docs/` | visão geral, requisitos e registro de mudanças |
| `src/agroconecta/` | código do núcleo de leitura de sensores |
| `tests/` | testes automatizados com `unittest` |

## Como executar os testes

```bash
python3 -m unittest discover -s tests -v
```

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

## Funcionalidades

- Normalização da umidade recebida dos sensores, com rejeição de valores fora da faixa;
- Classificação do talhão em `normal`, `atencao` ou `critico`;
- Recomendação de irrigação por talhão;
- Filtro dos alertas que exigem ação imediata da operação.

## Como executar os testes

```bash
python3 -m unittest discover -s tests -v
```

## Histórico de mudanças

| Versão | Mudança |
|---|---|
| 0.2.0 | Módulo de alertas de irrigação e testes de classificação |
| 0.1.0 | Estrutura inicial, documentação de escopo e leitura de sensores |

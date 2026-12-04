# Requisitos

## Requisitos funcionais

| Código | Requisito | Status |
|---|---|---|
| RF01 | Receber a leitura de umidade e temperatura de um talhão | Implementado |
| RF02 | Rejeitar leituras de umidade fora da faixa de 0 a 100% | Implementado |
| RF03 | Classificar o talhão em normal, atenção ou crítico | Implementado |
| RF04 | Gerar recomendação de irrigação a partir da classificação | Implementado |
| RF05 | Emitir relatório diário por talhão | Planejado |

## Requisitos não funcionais

| Código | Requisito |
|---|---|
| RNF01 | Executar em Python 3.11 ou superior, sem dependências externas |
| RNF02 | Ter testes automatizados para as regras de negócio |
| RNF03 | Manter os artefatos versionados no GitHub, com histórico de mudanças |

## Regras de negócio

- Umidade abaixo de 25% é situação crítica;
- Umidade entre 25% e 40% é situação de atenção;
- Umidade acima de 40% é situação normal.

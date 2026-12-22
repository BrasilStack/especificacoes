# Plano BS-001 — contratos e arquitetura mínimos

## Escopo
Propor RFC de tipos/dinheiro/erros/compatibilidade, ADR de linguagem/distribuição, JSON Schema de resultado genérico sintético e testes offline.

## Evidências
- `docs/rfc/0001-contratos-fundamentais.md`
- `docs/adr/0001-linguagem-e-distribuicao.md`
- `docs/schemas/resultado.v1.schema.json`
- `examples/resultado-sintetico.json`
- `tests/test_contract.py`

## Limites
RFC e ADR permanecem propostas. Schema e exemplos são genéricos/sintéticos; não representam decisão de stack, licença ou regra regulatória. JSON Schema cobre forma e tipos; teste semântico cobre a igualdade entre `scale` e quantidade de casas decimais. Nenhuma política de release foi aprovada.

## Verificação
Instalar `requirements-dev.txt` em ambiente isolado e executar `python3 -m unittest discover -s tests -v`. A suíte usa o validador Draft 2020-12 e testa exemplos válidos e inválidos.

<!-- brasilstack-brand:start -->
<p align="center">
  <img src="assets/branding/header.svg" alt="Especificações | BrasilStack" width="100%">
</p>
<p align="center">
  <img src="assets/branding/badge-projeto.svg" alt="Projeto: BrasilStack">
  <img src="assets/branding/badge-idioma.svg" alt="Idioma: PT-BR">
  <img src="assets/branding/badge-area.svg" alt="Domínio: Plataforma">
  <img src="assets/branding/badge-tipo.svg" alt="Tipo: Produto">
  <img src="assets/branding/badge-open-source.svg" alt="Open source: Apache-2.0">
</p>
<!-- brasilstack-brand:end -->

# especificacoes

RFCs, contratos, ADRs e padrões de interoperabilidade.

Projeto em planejamento; não utilizar como fonte oficial ou em produção.

## Contratos em proposta

- RFC: `docs/rfc/0001-contratos-fundamentais.md`
- ADR de linguagem/distribuição: `docs/adr/0001-linguagem-e-distribuicao.md`
- JSON Schema: `docs/schemas/resultado.v1.schema.json`
- Exemplo sintético: `examples/resultado-sintetico.json`

RFC e ADR aguardam revisão do mantenedor. Para validar o schema e os exemplos em ambiente local isolado:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

## Licença

Código aberto sob a [Apache License 2.0](LICENSE). A licença não concede direito de uso das marcas BrasilStack; materiais de terceiros seguem as próprias licenças.

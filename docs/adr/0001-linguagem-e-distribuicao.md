# ADR 0001 — linguagem e distribuição

- Estado: proposta; decisão do mantenedor pendente
- Data: 2026-12-22

## Contexto
O ecossistema precisa de contratos interoperáveis e componentes que possam ser usados por softwares empresariais em ambientes distintos. Não há requisito confirmado de escala, latência ou plataforma que justifique serviços distribuídos.

## Alternativas
- **Go para núcleo, regras e conectores; TypeScript para portal/SDK.** Aderente à arquitetura proposta no kit e permite binários e ferramentas web, mas cria duas stacks e ainda precisa de validação com casos de uso reais.
- **Uma única linguagem (Go ou TypeScript).** Reduz a superfície de manutenção, mas pode limitar integração em ecossistemas clientes. Não há evidência suficiente para escolher qual.
- **Python para todos os componentes.** Facilita pesquisa e protótipos, porém o kit não registrou ainda requisitos que sustentem sua adoção como stack comum.
- **Distribuição apenas por serviços.** Rejeitada como padrão inicial por criar operação e disponibilidade obrigatórias sem requisito demonstrado.

## Recomendação proposta
Manter contratos independentes de linguagem e preferir bibliotecas antes de serviços. Avaliar Go para núcleo/conectores e TypeScript para portal/SDK em incrementos reais, sem fixar essa recomendação antes de revisão e aceite do mantenedor. Distribuir bibliotecas por pacote próprio de cada linguagem somente após existir contrato aceito e processo de versionamento.

## Consequências
- Cada implementação deve validar o mesmo schema e fixtures de contrato.
- Não criar dependência de rede, banco ou transporte no domínio.
- Releases e licença ficam fora deste ADR e exigem decisões próprias.

## Decisão
Pendente. Este documento registra opções e recomendação; não autoriza adoção de linguagem, distribuição ou licença.

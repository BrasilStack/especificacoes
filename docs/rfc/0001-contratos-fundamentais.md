# RFC 0001 — contratos fundamentais

- Estado: proposta para revisão do mantenedor
- Tipo: fundação de interoperabilidade
- Compatibilidade: proposta inicial; ainda sem versão publicada

## Problema
Os repositórios precisam trocar valores e resultados sem depender de uma linguagem, banco ou transporte específico. Representações ambíguas de dinheiro, erros sem estrutura e mudanças sem versão dificultam testes e auditoria.

## Proposta

1. JSON Schema Draft 2020-12 descreve os payloads de intercâmbio. A validação estrutural não substitui validação semântica do domínio.
2. Valores monetários são strings decimais sem expoente, acompanhadas de código de moeda e escala explícita. A representação normalizada tem exatamente `scale` dígitos fracionários; para escala zero, não contém ponto decimal. Não usar `float` binário como representação de domínio. Arredondamento e unidade mínima precisam ser definidos pelo contrato de cada domínio.
3. Erros carregam código estável, mensagem segura para usuário, correlação e detalhes opcionais não sensíveis. Consumidores não devem depender de texto de mensagem para lógica.
4. Versões de contrato seguem `major.minor`; mudança incompatível aumenta major, adição compatível aumenta minor. Enquanto não houver política formal de releases, a versão é proposta e não indica publicação.
5. Datas e períodos com efeito jurisdicional devem explicitar jurisdição e semântica temporal nos contratos específicos; este RFC não define vigência legal.

## Exemplo
`../schemas/resultado.v1.schema.json` descreve um resultado genérico. Os valores em `../examples/resultado-sintetico.json` são fictícios.

## Alternativas consideradas
- Números JSON para dinheiro: rejeitado por não preservar precisão decimal de forma portável entre consumidores.
- Objetos de erro livres: rejeitado porque códigos e correlação não seriam interoperáveis.
- Contratos ligados a OpenAPI/HTTP: adiado; os contratos precisam funcionar em bibliotecas e mensagens além de HTTP.

## Riscos e questões abertas
- JSON Schema não compara a quantidade de casas decimais com a propriedade `scale`; consumidores validam essa relação como regra semântica adicional.
- Escala monetária não implica arredondamento ou regra fiscal.
- Padrão de versionamento e distribuição precisa de decisão do mantenedor antes de releases.
- A revisão deve avaliar limites de comprimento, dados sensíveis nos detalhes de erro e compatibilidade entre linguagens.

## Decisão
Proposta em revisão. Nenhuma linguagem, licença, política de release ou regra regulatória é aprovada por este documento.

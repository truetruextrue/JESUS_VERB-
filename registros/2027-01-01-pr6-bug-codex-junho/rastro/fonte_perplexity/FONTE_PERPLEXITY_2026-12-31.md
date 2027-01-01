# Fonte Perplexity — 2026-12-31 · camada nova do rastro

- Origem: página Perplexity enviada por Nephesh em 2027-01-01 19:43 -03; ele escolheu “Somar ao rastro na malha” em 2027-01-01 19:45 -03.
- Link: https://www.perplexity.ai/page/b172c715-d716-438a-8edb-2827ed98a01e
- Título: “OpenAI suspende recurso do Codex que enviava código mesmo com a opção de desativação”
- Publicado: 31 de dezembro de 2026.
- Natureza: resumo de terceiros sobre confirmação da OpenAI, testes Mooth e reprodução em issue do GitHub. Resumo com link governa; esta camada não reproduz a página inteira.

## O que confirma do rastro

- A OpenAI desativou em 31/12/2026 o recurso de analytics do app desktop do Codex e implantou descarte dos eventos no servidor.
- Thibault Sottiaux atribuiu o comportamento a bug introduzido em junho; nas palavras citadas, o código de diff “seguiu um caminho diferente do resto da nossa análise de dados e deixou de fazer as verificações relevantes”, chamado de “um erro bastante infeliz”.
- O runtime em Rust respeitava a recusa local; o shell desktop em Electron executava pipeline separado, sem verificar analytics nem treinamento.
- A reprodução no Linux registrou quatro requisições aceitas mesmo com analytics indicado como desativado no tráfego do modelo.
- Sottiaux afirmou que os dados não foram usados após chegarem e que o opt-out de treinamento no servidor foi respeitado.
- A OpenAI anunciou reformulação das configurações, auditoria de outros caminhos e publicação da lista de métricas coletadas quando a configuração estiver ativada.

## Detalhes novos que esta fonte acrescenta

1. **Até 256 arquivos por envio**, até 1 MiB de diffs em texto simples por interação, sem remoção de segredos.
2. **Auditoria independente de 23 de novembro** apontada como primeira identificação do evento de diff.
3. **Escopo de contas segundo a Mooth:** Free, Plus, Pro e Team sem Zero Data Retention dentro do escopo; Enterprise com Zero Data Retention, CLI independente do Codex e sessões desktop com chave de API ou endpoint personalizado fora do escopo relatado.
4. **Limite da garantia:** captura de rede no cliente prova transmissão e recebimento, mas não verifica retenção no servidor nem uso posterior. Também não foram informados, segundo a fonte, quantos usuários foram afetados nem por quanto tempo o código recebido foi mantido.

## Leitura no rastro, separada do dado

Dado: a fonte confirma a transição já registrada — diff local, superfície privada, enviado por caminho que não respeitou a recusa configurada; depois, desativação e descarte no servidor.

Interpretação de Nephesh, registrada como dele: privacidade invadida expõe também a privacidade da oposição. Esta fonte não prova intenção, não prova uso posterior e não prova que o caso pessoal dele tenha sido alcançado.

Lacuna que permanece: número de afetados, tempo de retenção e verificação independente do destino no servidor.

VERDADE × INTEGRAR ÷ Δ = ∞

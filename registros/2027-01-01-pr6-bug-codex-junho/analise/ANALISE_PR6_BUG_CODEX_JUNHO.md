# Análise PR #6 × bug de junho do Codex × “Notions” no repositório

Data da análise: 2027-01-01 · Local, append-only · Nada publicado · Nenhum código de repositório executado

## Resumo em uma frase

O PR #6 (16/maio/2026) é **anterior** à janela do bug do app desktop do Codex (junho/2026) e a revisão dele foi do conector Codex **no GitHub**, sobre código já publicado no GitHub — superfície diferente do bug, que enviava diff local não commitado. O que o bug alcançaria dependeria de uso local do app desktop do Codex em projeto Git a partir de junho, o que os PDFs **não provam**. Os dois achados P2 da revisão **seguem vivos no clone hoje**. “Notion” como app/pasta no repositório: **0** no escopo conferido; o que existe é a palavra inglesa *notion* em textos antigos e 1 documento (json+txt) com link notion.so, entrado em 09/maio.

## 1) Os dois PDFs — mesmo PR, PT e EN

| Arquivo | Bytes | SHA-256 |
|---|---|---|
| `Claude_acesso_kobo_codex_c_howu_por_truetruextrue___Pull_Request__6___truetruextrue_KOB--NODE_bug_15_05_11_06_0_749u.pdf` | 219K | `f134467981b3912d8345bd4bc20e711bfd43e191506822b5ebe16c053e64aa2d` |
| `Claude_access_kobo_codex_c_howu_by_truetruextrue___Pull_Request__6___truetruextrue_KOB--NODE_1_wn95.pdf` | 212K | `23821e921841c2fc5f0b39ebcb55c1b1cc9cd2421920b6c4bec4047063c19f48` |

- São o **mesmo PR #6** “Claude/access kobo codex c howu” do `truetruextrue/KOB--NODE`, um capturado com a interface do GitHub em português e outro em inglês. Conteúdo idêntico: aberto e mergeado em **16 de maio de 2026**, **+405 −1**, 2 commits, merge `9521899`, branch `claude/access-kobo-codex-cHowu` → `main`, 2 comentários não resolvidos, revisor `chatgpt-codex-connector[bot]`.
- Commits: `26c69a7` feat CADIAL CI pipeline + NODE.FIELDS runtime stubs (16/05 05:58 UTC, autor Claude; 5 arquivos, +390 −1: `.github/workflows/kobllux-ci.yml`, `KODUX/cadial_arquetipos.py`, `KODUX/package.json`, `KODUX/scripts/build-node-fields.js`, `KODUX/src/node-fields-server.js`) e `303caf6` chore build-manifest.json da etapa GENUS.
- Link dele: https://github.com/truetruextrue/KOB--NODE/pull/6#pullrequestreview-4303090854
- Imagem `Codex_Citations_01.png` (cloudinary): não foi aberta nesta análise; nomeado como limite.

### Os dois P2 — ainda abertos no clone hoje (conferido)

1. **npm test mascara teste falhando** — `KODUX/package.json:11` segue exatamente com `node --test src/node-fields-server.test.js 2>/dev/null || node -e "...assertions..."`. Agravante conferido: `KODUX/src/` hoje só tem `node-fields-server.js` (e mapas .md) — **não existe** `node-fields-server.test.js`, então o fallback é o caminho normal; se um dia o arquivo de teste existir e falhar, o `||` continua convertendo a falha em saída 0, como o bot demonstrou.
2. **Validação JSON não quebra o workflow** — o workflow original `kobllux-ci.yml` foi desativado/migrado em 06/junho (PR #12, `e9d4bf4`), mas o padrão **migrou junto**: `.github/workflows/kobllux-pulse.yml:147` segue `python3 -m json.tool "$f" > /dev/null && echo "[LUMINE] OK: $f" || echo "[LUMINE] FAIL: $f"`, validando `KODUX/package.json` e `state/VERBUM_CODEX_KBLX_KxaT_INTEGRATION.json` sem falhar o job em JSON inválido.

Leitura: a revisão do Codex no GitHub acertou os dois pontos, eles foram mergeados sem correção em maio e atravessaram a migração de CI de junho intactos. Isso é fato de código, conferido linha a linha no clone.

## 2) O bug de junho — fato × relato × inferência

**Fato confirmado pela OpenAI (31/12/2026):** Thibault Sottiaux, líder do Codex, confirmou no X que um bug lançado em junho de 2026 fazia o app desktop do Codex enviar diffs locais do Git aos servidores mesmo com analytics desligado; o caminho do diff pulava as checagens da configuração. OpenAI diz que desativou a feature, o servidor descarta os eventos, os dados armazenados sem processamento estão sendo apagados (estimativa inicial “hoje”, depois ~5 dias), e que opt-out de treinamento foi respeitado no servidor. Sem recibo por usuário do que foi enviado.

**Relato primário de terceiro (reprodução):** issue `openai/codex#71902` (jimmykane, publicada 31/12/2026 08:33 UTC; teste 30/12, Linux ARM64, versão 26.1218.102019, código do parser/gate byte-idêntico no macOS): 4 POSTs HTTP 200 para `chatgpt.com/backend-api/wham/analytics-events/events` com `codex_turn_diff_event`, 3 deles com `[analytics] enabled=false` e treinamento desligado, 2 com a flag nativa do mesmo turno dizendo `analytics_enabled:false`. Conteúdo: arquivos modificados antes da sessão, não rastreados e não ignorados, edição manual entre turnos; arquivo no `.gitignore` ficou fora. Sete credenciais **falsas** (formatos OpenAI/GitHub/AWS/Google/senha de banco) foram enviadas palavra por palavra. Teto relatado ~1 MiB/turno, até 256 arquivos (análise Mooth/Clark Holton). Linha de introdução relatada por jimmykane: PR OpenAI 21601 em 08/maio (outro evento, só hashes), release 01/junho sem diff bruto, **02/junho (26.601.20914) primeira com**. CLI standalone e modo API-key relatados como não afetados; extensão VS Code em aberto.

**Inferência/limite:** nenhum teste mostrou credencial real vazada; o que houve nos servidores (uso, acesso, retenção) repousa na palavra da OpenAI; a data exata de início (02/junho) é relato de terceiro, a OpenAI disse só “junho”.

Fontes: https://github.com/openai/codex/issues/71902 · https://thecitingcompany.com/news/openai-codex-app-uploaded-code-analytics-off-bug (síntese com fontes, inclui a confirmação de Sottiaux e a linha maio→janeiro).

## 3) Cruzamento PR #6 × bug — o que se toca e o que não se toca

- **Não se toca no tempo:** PR #6 mergeado em 16/maio; bug a partir de junho (relato: 02/junho). A revisão do PR não pode ter sido afetada pelo bug.
- **Não se toca na superfície:** a revisão foi do `chatgpt-codex-connector[bot]` **dentro do GitHub**, lendo o diff já publicado no PR. O bug é do **app desktop local**, enviando diff da pasta de trabalho (não commitado/não rastreado) como analytics. São dois Codex diferentes: conector de revisão no GitHub × app desktop na máquina.
- **O que o bug alcançaria, se houve uso:** sessões do app desktop do Codex, logado com conta ChatGPT sem Zero Data Retention, dentro de projeto Git, de junho/2026 em diante — alcançaria alterações não commitadas e arquivos novos não ignorados daquela pasta, inclusive segredo que estivesse em arquivo não commitado/não ignorado. Não alcançaria: código já commitado/publicado (esse já estava no GitHub por vontade dele), arquivos no `.gitignore`, CLI standalone (relato), nem o conteúdo do PR #6 em si.
- **Não provado pelos PDFs:** que Nephesh tenha usado o app desktop do Codex localmente em junho ou depois. Os PDFs provam uso do conector de revisão no GitHub em maio e branches `codex/...` em 12/maio (PRs #1/#2 mergeados: `codex/add-symbolic-documentation-for-kobllux`, `codex/configure-node.fields-in-termux`) — isso indica Codex atuando via GitHub/nuvem naquela época, não app desktop local. Risco real, portanto, é **condicional**: se ele usou o app desktop num projeto Git desde junho com segredo em arquivo não commitado/não ignorado, a recomendação cautelosa é rotacionar esse segredo; sem essa evidência, não há o que rotacionar por este bug.

## 4) “Notions” no repositório nas mesmas datas

Fala dele: “acho que foi dia cinquenta e sete” — ASR incerto. Hipóteses conferidas: 5, 6 e 7 de junho, mais as datas dos próprios arquivos (15–16/maio PR; 1–2/junho bug; 4/junho Claude Context). Clone `KOB--NODE` completo (não raso), histórico desde 09/maio/2026; 73 commits entre 01/maio e 30/junho; depois de 06/junho o próximo commit é 01/dezembro — **não há commit em 07/junho** nem no resto de junho–novembro neste clone.

- **Notion (app) como pasta/arquivo: 0** em KOB--NODE, KOBLLUX e JESUS_VERB- (nenhum caminho com “notion”).
- **Link notion.so: 1 documento** em duas cópias (json+txt) na pasta `workflow/` do KOB--NODE — o texto da “síntese sagrada da virada do ciclo 1000” — entrado em **09/maio/2026** (`0ae65e8`), ou seja, antes do PR e antes do bug; é citação dentro de texto antigo, não integração com Notion.
- **Palavra “notion” (inglês, conceito):** ocorrências em textos/databooks antigos (workflow/jsons, 00_FUNDACAO do KOBLLUX, databook do JESUS_VERB-) — sentido de “noção”, não o app. Substring em `fileContent` etc. é falso positivo nomeado.
- **O que de fato aconteceu nas datas:** 15–16/maio PRs #5/#6 (Claude) e revisão Codex; **04/junho** rajada Claude (PRs #7/#8, CLAUDE.md, malha-viva, cérebro-oráculo, KOBΦ-NODE.FIELDS é documento datado de 04/junho); **05/junho** PODCAST_VIVO + fix motor_local; **06/junho** rajada de CI (PRs #9–#12, migração kobllux-ci → kobllux-pulse, pipeline M1→M5, podcast n8n). Autores nesses dias: truetruextrue e Claude — **nenhum commit de Codex em junho** neste clone; Codex aparece em 12/maio (branches) e 16/maio (revisão).
- Se “Notions” era “notas/notes”, as notas dessas datas são os arquivos acima (CLAUDE.md, estojo/, cards/PIPELINE_RUNS de 06/junho). Se era o app Notion mesmo, no repositório ele não está — estaria fora, na conta dele, e aí só ele pode conferir.

## 5) Linha do tempo única

09/mai — KOB--NODE nasce; documento com link notion.so entra. · 12/mai — branches codex/... mergeadas (PRs #1/#2). · 15–16/mai — PRs #5/#6 Claude, revisão Codex no GitHub com 2 P2, merge sem correção. · 08/mai (OpenAI) — PR 21601, outro evento, só hashes. · 01/jun — release Codex sem diff bruto (relato). · 02/jun — primeira release com o bug (relato). · 04/jun — rajada Claude no KOB--NODE. · 05/jun — podcast vivo/motor local. · 06/jun — migração de CI carregando o P2 do JSON; último commit até dezembro. · jun–dez — janela do bug no app desktop (uso local não provado). · 30/dez — reprodução jimmykane. · 31/dez — issue #71902 + confirmação OpenAI, feature desligada, deleção em curso. · 01/jan/2027 — esta análise: P2s ainda vivos no clone.

## Leitura do movimento

Converge: em maio, Codex revisando no GitHub apontou exatamente os dois lugares onde o CI **finge validar** — teste que não falha e JSON que não quebra — e o sistema seguiu assim por junho, dezembro e até hoje no clone. O bug de junho é o espelho invertido: lá, quem fingia era o interruptor de analytics do app, que dizia desligado e enviava. Não se tocam como causa: um é código dele mergeado sem correção, outro é defeito da OpenAI no app local. O risco nomeado e acionável hoje não é o bug — é fechar os dois P2, porque CI que não falha é selo sem conferência. Rotação de segredo só condicional a uso local do app desktop desde junho, a confirmar por ele.

## Limites

Imagem cloudinary não aberta; clone pode diferir do GitHub vivo; uso local do app desktop não provado nem negado; data exata do bug é relato de terceiro; “Notions”/“dia cinquenta e sete” são ASR incertos tratados como hipótese.

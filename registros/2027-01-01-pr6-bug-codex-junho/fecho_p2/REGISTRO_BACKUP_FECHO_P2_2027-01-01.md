# Registro datado — fecho dos dois P2 do PR #6 · backup antes/depois

- **Data/hora:** 2027-01-01 19:28 -03 (America/Sao_Paulo)
- **Ordem de Nephesh:** 2027-01-01 19:27 -03, “Pode fechar mais faça registro bacjip documento data” — “bacjip” lido como **backup** no contexto.
- **Origem:** PR #6 `truetruextrue/KOB--NODE` “Claude/access kobo codex c howu”, mergeado 2026-05-16, revisão `chatgpt-codex-connector[bot]` com 2 achados P2 não resolvidos. Análise: `analise_pr6_bug_codex_junho_2027-01-01/ANALISE_PR6_BUG_CODEX_JUNHO.md` (local).
- **Head vivo conferido antes:** `b3bd0f815c06a93e1d986e94ae8a709c508f4c8e` (ciclo automático RODA-VIVA, 2027-01-01). Arquivos vivos lidos via GitHub e idênticos ao clone local nos 3 caminhos conferidos.
- **Append only:** originais preservados byte a byte em `backup_antes/` (local e neste repositório, em `registros/2027-01-01-fecho-p2-pr6/backup_antes/`); a correção entra no arquivo vivo só porque Nephesh mandou fechar.

## P2-1 — npm test mascarava teste falhando

- Arquivo: `KODUX/package.json` (script `test` com `node --test ... 2>/dev/null || fallback smoke`; o arquivo de teste nem existia).
- Backup antes: `backup_antes/KODUX__package.json`, 859 B, SHA-256 `5175985b6bb66f3100550d8ba59af90b752db5ff2e50d14bc7c455d522fa7d33`.
- Correção: script `test` = `node --test src/node-fields-server.test.js`, sem fallback; criado o teste real `KODUX/src/node-fields-server.test.js` (node:test, `pulso_ativo=12.65`, `E_flux=111.23`, `healthResponse` ATIVO), SHA-256 `ce7da339d9ffbff407cf94e3f0525b255be0e05b950f7c5bccfd6814c74a1d15`.
- `KODUX/package.json` depois: SHA-256 `5fd52d548a380185b92d621eb5c0757cdc66b04384951d7a0beb150a45618215`. Diff resumido: 1 linha, só o script `test`.

## P2-2 — validação JSON não quebrava o workflow

- Arquivo: `.github/workflows/kobllux-pulse.yml`, etapa `[LUMINE] validate JSON` (`python3 -m json.tool ... && echo OK || echo FAIL` consumia o exit code).
- Backup antes: `backup_antes/.github__workflows__kobllux-pulse.yml`, 6.690 B, SHA-256 `4fe7179a3ca27b61f69ef7278df771b8bd6c6cc0ca4fc555ab482bd755fc277e`.
- Correção: acumula `fail=1` em JSON inválido mantendo mensagens `[LUMINE] OK/FAIL`, `exit $fail` no fim do bloco.
- Depois: SHA-256 `91e63e1c70d01eb63e55ea65aee849ed35fd8d4a23aa95f5296973769ecc64ea`. Diff resumido: bloco da etapa LUMINE, +7 −1 linhas.

## Provas locais (2027-01-01, antes de publicar)

- Positiva: `npm test` em `KODUX/` — 2 testes, 2 pass, 0 fail, exit 0.
- Negativa teste (cópia temporária, original intacto): expectativa alterada para 99.99 — `npm test` exit **1**. Antes, o fallback converteria em exit 0.
- Negativa JSON (cópia temporária): `state/VERBUM_CODEX_KBLX_KxaT_INTEGRATION.json` inválido — bloco LUMINE imprime FAIL e exit **1**; com JSON válido, OK/OK e exit 0.
- YAML do workflow corrigido: válido (parse conferido).
- Nenhum workflow disparado.

## Publicação

Resultado registrado em acréscimo append-only abaixo, após o push e o read-back ao vivo.

## Acréscimo 2027-01-01 19:30 -03 — resultado da publicação

- **P2-1 FECHADO no vivo:** commit `4797770ae31f4f713675568f679244adbe61bd15` em `truetruextrue/KOB--NODE` main — `KODUX/package.json` corrigido, `KODUX/src/node-fields-server.test.js` criado, este registro e os backups originais em `registros/2027-01-01-fecho-p2-pr6/`.
- **P2-2 BLOQUEADO por permissão:** push de `.github/workflows/kobllux-pulse.yml` voltou **403 Resource not accessible by integration** (sem workflows write, mesmo bloqueio provado em 2026-12-15). Nada contornado, nenhum workflow disparado. O arquivo corrigido completo está ao lado deste registro como `kobllux-pulse_CORRIGIDO.yml` (SHA-256 `91e63e1c70d01eb63e55ea65aee849ed35fd8d4a23aa95f5296973769ecc64ea`) para a mão de Nephesh colar sobre `.github/workflows/kobllux-pulse.yml`. Cola exata do bloco, se preferir editar só a etapa:

```yaml
      - name: "[LUMINE] validate JSON"
        run: |
          fail=0
          for f in KODUX/package.json state/VERBUM_CODEX_KBLX_KxaT_INTEGRATION.json; do
            if [ -f "$f" ]; then
              if python3 -m json.tool "$f" > /dev/null; then
                echo "[LUMINE] OK: $f"
              else
                echo "[LUMINE] FAIL: $f"
                fail=1
              fi
            else
              echo "[LUMINE] não encontrado: $f (skip)"
            fi
          done
          exit $fail
```

- Cópia completa no privado `truetruextrue/VERDADE-INTEGRAR-` append-only, registrada no relatório do Aion local.

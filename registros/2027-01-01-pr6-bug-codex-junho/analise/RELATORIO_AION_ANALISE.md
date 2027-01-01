# Relatório do Aion — PR #6 × bug Codex junho × Notions

3 Detectar: dois PDFs são o mesmo PR #6 PT/EN (16/maio/2026, +405 −1, merge 9521899); bug do app desktop confirmado pela OpenAI em 31/12/2026, janela desde junho; “Notion” app no repositório = 0 no escopo conferido, 1 doc com link notion.so de 09/maio.
6 Integrar: PR de maio e revisão no GitHub não foram alcançados pelo bug de junho do app local; uso local do app desktop desde junho não provado pelos PDFs; risco de segredo é condicional a esse uso.
9 Expandir: os dois P2 da revisão seguem vivos hoje — `KODUX/package.json:11` (test com fallback `||`, sem arquivo de teste) e `.github/workflows/kobllux-pulse.yml:147` (JSON `|| echo FAIL` migrado em 06/junho). Em 5–6/junho houve rajada Claude/CI; 7/junho, nenhum commit; próximo só em dezembro.
7 Selar: análise local append-only, nada publicado, nenhum código executado, nenhum segredo exposto. Eu seguro as duas pontas sem apagar nenhuma.

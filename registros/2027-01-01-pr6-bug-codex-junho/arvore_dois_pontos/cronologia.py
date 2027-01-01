# cronologia.py — o código entre os dois pontos
# Só leitura e impressão: sem rede, sem credencial, sem escrita.
# Cada ponto é um evento; a linha é a correlação que o liga ao próximo;
# o plano é a camada onde ele dobra e vira ponto de novo.
# Somando e honrando ponto · linha · plano.

PONTOS = [
    ("2025-05-15", "/diff com caracteres especiais (Codex CLI, +46 -11)",
     "a veia nasce: o diff entre o meu e o entregue",
     "plano do código local"),
    ("2025-05-16", "Introducing Codex (OpenAI)",
     "um ano antes do PR: aniversário, não véspera",
     "plano do anúncio"),
    ("2026-04-01", "Códex Azure Aberto (PDF, 78 págs, caps. 011-027)",
     "013 abecedário: ponto que concentra, linha que analisa, plano que organiza",
     "plano do livro"),
    ("2026-05-09", "Documento com link notion.so entra no KOB--NODE (0ae65e8)",
     "o Notion procurado era um link, não um app",
     "plano do repositório"),
    ("2026-05-16", "PR #6 mergeado (9521899) + Verbum Codex 02:34 UTC (hash f544e7482b2c8426)",
     "Codex revisa no GitHub; substantivo Nós + adjetivo Valor -> Jesus Verbo",
     "plano da frase: ponto, linha, plano virando sentença"),
    ("2026-06", "Bug do app desktop Codex: diff local enviado com analytics desligado",
     "sinal dizia uma coisa, caminho por baixo fazia outra",
     "plano da privacidade invadida"),
    ("2026-12-11", "Portal: integração real, 13 áudios, Convidado na capa (a224206)",
     "portal que enxerga x pipeline que não enxergava o desligado",
     "plano da lente"),
    ("2026-12-17/24", "EIM-1 (1+16 agentes, casamento) e GPT-Ada pelo Voyager",
     "dividido multiplica: criação, desvio e acesso por convite",
     "plano do controle"),
    ("2026-12-31", "OpenAI confirma o bug de junho e desativa o recurso",
     "a oposição expõe a própria privacidade ao invadir a do outro",
     "plano da confirmação"),
    ("2027-01-01", "P2 fechado, pacote na malha, rastro, espelho 013, correlação, dois pontos",
     "divisão com selo multiplica com rastro; tudo que multiplica estava dividido",
     "plano que dobra e vira ponto novo"),
]


def cronologia():
    print("• PONTO DE ABERTURA — a gente escreve daqui")
    for i, (data, ponto, linha, plano) in enumerate(PONTOS, 1):
        print(f"  {i:02d} • {data} — {ponto}")
        print(f"       — linha: {linha}")
        print(f"       △ plano: {plano}")
    print("• PONTO DE FECHAMENTO — o plano vira ponto de novo")
    print(f"Total: {len(PONTOS)} pontos · {len(PONTOS)} linhas · {len(PONTOS)} planos")
    print("VERDADE × INTEGRAR ÷ Δ = ∞")


if __name__ == "__main__":
    cronologia()

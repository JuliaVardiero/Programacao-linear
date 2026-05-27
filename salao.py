import gurobipy as gp
from gurobipy import GRB

# Criar o modelo
model = gp.Model("SalaoBeleza")

# ==============================================
# 1. CRIAR AS VARIÁVEIS DE DECISÃO
# ==============================================
# xi são números inteiros não negativos (quantidade de serviços)
x1 = model.addVar(vtype=GRB.INTEGER, name="corte_simples", lb=0)
x2 = model.addVar(vtype=GRB.INTEGER, name="corte_tratamento", lb=0)
x3 = model.addVar(vtype=GRB.INTEGER, name="progressiva", lb=0)
x4 = model.addVar(vtype=GRB.INTEGER, name="coloracao", lb=0)
x5 = model.addVar(vtype=GRB.INTEGER, name="mao", lb=0)
x6 = model.addVar(vtype=GRB.INTEGER, name="pe", lb=0)
x7 = model.addVar(vtype=GRB.INTEGER, name="mao_pe", lb=0)
x8 = model.addVar(vtype=GRB.INTEGER, name="cilios", lb=0)
x9 = model.addVar(vtype=GRB.INTEGER, name="sobrancelha", lb=0)
x10 = model.addVar(vtype=GRB.INTEGER, name="sobrancelha_henna", lb=0)

# ==============================================
# 2. DEFINIR A FUNÇÃO OBJETIVO (MAXIMIZAR RECEITA)
# ==============================================
# Receita por serviço:
# Corte simples: R$60, Corte+tratamento: R$100, Progressiva: R$200, Coloração: R$150
# Mão: R$30, Pé: R$40, Mão+Pé: R$50
# Cílios: R$100, Sobrancelha: R$30, Sobrancelha+Henna: R$40
receita = (60*x1 + 100*x2 + 200*x3 + 150*x4 + 30*x5 + 40*x6 + 50*x7 + 100*x8 + 30*x9 + 40*x10)

model.setObjective(receita, GRB.MAXIMIZE)

# ==============================================
# 3. DEFINIR AS RESTRIÇÕES
# ==============================================
# Restrição 1: Tempo disponível nas cadeiras de cabeleireiro (1620 minutos)
# Corte simples (45 min), Corte+tratamento (60 min), Progressiva (120 min), Coloração (90 min)
model.addConstr(45*x1 + 60*x2 + 120*x3 + 90*x4 <= 1620, "tempo_cabeleireiro")

# Restrição 2: Tempo disponível nas cadeiras de manicure (1080 minutos)
# Mão (40 min), Pé (50 min), Mão+Pé (90 min)
model.addConstr(40*x5 + 50*x6 + 90*x7 <= 1080, "tempo_manicure")

# Restrição 3: Tempo disponível na maca para cílios/sobrancelha (540 minutos)
# Cílios (90 min), Sobrancelha (30 min), Sobrancelha+Henna (45 min)
model.addConstr(90*x8 + 30*x9 + 45*x10 <= 540, "tempo_maca")

# ==============================================
# 4. OPCIONAL: Adicionar restrições de não-negatividade
# ==============================================
# As variáveis já têm lb=0 na definição, então não precisamos adicionar explicitamente

# ==============================================
# 5. EXECUTAR A OTIMIZAÇÃO
# ==============================================
model.optimize()

# ==============================================
# 6. EXIBIR OS RESULTADOS
# ==============================================
if model.Status == GRB.OPTIMAL:
    print("\n" + "="*50)
    print("SOLUÇÃO ÓTIMA ENCONTRADA!")
    print("="*50)
    print(f"\nRECEITA TOTAL MÁXIMA: R$ {model.ObjVal:.2f}")
    print("\nQUANTIDADE DE SERVIÇOS A REALIZAR:")
    print("-"*40)
    print(f"Corte simples:         {x1.X:.0f} unidades")
    print(f"Corte + tratamento:    {x2.X:.0f} unidades")
    print(f"Progressiva:           {x3.X:.0f} unidades")
    print(f"Coloração:             {x4.X:.0f} unidades")
    print(f"Mão:                   {x5.X:.0f} unidades")
    print(f"Pé:                    {x6.X:.0f} unidades")
    print(f"Mão + Pé:              {x7.X:.0f} unidades")
    print(f"Cílios:                {x8.X:.0f} unidades")
    print(f"Sobrancelha:           {x9.X:.0f} unidades")
    print(f"Sobrancelha + Henna:   {x10.X:.0f} unidades")

    print("\nUTILIZAÇÃO DOS RECURSOS:")
    print("-"*40)

    # Calcular uso dos recursos
    uso_cabeleireiro = 45*x1.X + 60*x2.X + 120*x3.X + 90*x4.X
    uso_manicure = 40*x5.X + 50*x6.X + 90*x7.X
    uso_maca = 90*x8.X + 30*x9.X + 45*x10.X

    print(f"Cadeiras cabeleireiro: {uso_cabeleireiro:.0f} / 1620 min ({uso_cabeleireiro/1620*100:.1f}%)")
    print(f"Cadeiras manicure:     {uso_manicure:.0f} / 1080 min ({uso_manicure/1080*100:.1f}%)")
    print(f"Maca (cílios/sobr.):   {uso_maca:.0f} / 540 min ({uso_maca/540*100:.1f}%)")

elif model.Status == GRB.INFEASIBLE:
    print("O problema não tem solução viável. Verifique as restrições.")
elif model.Status == GRB.UNBOUNDED:
    print("O problema é ilimitado. Verifique a função objetivo.")
else:
    print(f"Status da solução: {model.Status}")

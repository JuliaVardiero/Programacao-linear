import gurobipy as gp
from gurobipy import GRB

# Criar modelo
model = gp.Model("Problema_Agricultura")

# Parâmetros
num_fontes = 10
num_destinos = 4
capacidade_fonte = 540
demandas = [2500, 1000, 1000, 900]

# Custos por destino (apenas um vetor)
custos_destino = [0.05, 0.2, 0.25, 0.4]

# Variáveis de decisão
x = {}
for i in range(num_fontes):
    for j in range(num_destinos):
        x[i, j] = model.addVar(lb=0, name=f"x{i+1}_{j+1}")

# Função objetivo: usa o vetor de custos
model.setObjective(
    gp.quicksum(custos_destino[j] * x[i, j]
                for i in range(num_fontes)
                for j in range(num_destinos)),
    GRB.MINIMIZE
)

# Restrições de capacidade das fontes
for i in range(num_fontes):
    model.addConstr(
        gp.quicksum(x[i, j] for j in range(num_destinos)) <= capacidade_fonte,
        name=f"Capacidade_Fonte_{i+1}"
    )

# Restrições de demanda dos destinos
for j in range(num_destinos):
    model.addConstr(
        gp.quicksum(x[i, j] for i in range(num_fontes)) == demandas[j],
        name=f"Demanda_Destino_{j+1}"
    )

# Resolver
model.optimize()

# Resultados
if model.status == GRB.OPTIMAL:
    print(f"\nCusto total mínimo: R$ {model.objVal:.2f}")
    print("\nFluxos ótimos por destino:")

    # Agregar por destino para visualização
    for j in range(num_destinos):
        total_destino = sum(x[i, j].x for i in range(num_fontes))
        print(f"\nDestino {j+1} (custo: {custos_destino[j]}):")
        print(f"  Demanda atendida: {total_destino:.2f} / {demandas[j]}")
        for i in range(num_fontes):
            if x[i, j].x > 0:
                print(f"    Fonte {i+1}: {x[i, j].x:.2f}")
else:
    print("Problema sem solução ótima.")

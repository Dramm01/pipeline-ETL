from extract import extract
from transform import transform
from load import load


print("Iniciando pipeline...")


clientes, produtos, vendas = extract()

print("Extração concluída")


df, relatorio_clientes, relatorio_produtos, relatorio_vendas = transform(
    clientes,
    produtos,
    vendas
)

print("Transformação concluída")


load(
    df,
    relatorio_clientes,
    relatorio_produtos,
    relatorio_vendas
)

print("Pipeline finalizada com sucesso!")
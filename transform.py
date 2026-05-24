import pandas as pd

def transform(clientes,produtos,vendas):
    # clientes

    print(clientes.isnull().sum())
    print(clientes.duplicated().sum())
    print(clientes[clientes["idade"] < 0])

    clientes["cidade"] = clientes["cidade"].fillna("Não informado")
    clientes = clientes.drop_duplicates()
    clientes = clientes[clientes["idade"] > 0]
    clientes["cidade"] = clientes["cidade"].str.upper()


    # produtos

    print(produtos.isnull().sum())
    print(produtos.duplicated().sum())
    print(produtos[produtos["preco"] < 0])

    produtos = produtos.dropna(subset=["preco"])
    produtos = produtos[produtos["preco"] > 0]
    produtos = produtos.drop_duplicates()


    # vendas

    print(vendas.isnull().sum())
    print(vendas.duplicated().sum())
    print(vendas[vendas["quantidade"] < 0])

    vendas = vendas.dropna(subset=["quantidade"])
    vendas = vendas[vendas["quantidade"] > 0]

    vendas["data_venda"] = pd.to_datetime(
    vendas["data_venda"],
    errors="coerce"
    )   

    vendas = vendas.dropna(subset=["data_venda"])
    vendas = vendas.drop_duplicates()


    # merge

    df = pd.merge(
    vendas,
    clientes,
    on="id_cliente",
    how="inner"
    )

    df = pd.merge(
    df,
    produtos,
    on="id_produto",
    how="inner"
    )


    df["total"] = df["quantidade"] * df["preco"]


    # relatorios

    relatorio_clientes = df.groupby(
    "nome"
    )["total"].sum().reset_index()

    relatorio_produtos = df.groupby(
    "produto"
    )["total"].sum().reset_index()

    relatorio_vendas = df.groupby(
    "data_venda"
    ).agg({
    "total": "sum",
    "id_venda": "count",
    "quantidade": "sum"
    }).reset_index()


    return (
    df,
    relatorio_clientes,
    relatorio_produtos,
    relatorio_vendas
)
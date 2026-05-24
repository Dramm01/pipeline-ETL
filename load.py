def load(
    df,
    relatorio_clientes,
    relatorio_produtos,
    relatorio_vendas
):

    df.to_csv(
        "base_tratada.csv",
        index=False
    )

    relatorio_clientes.to_csv(
        "relatorio_clientes.csv",
        index=False
    )

    relatorio_produtos.to_csv(
        "relatorio_produtos.csv",
        index=False
    )

    relatorio_vendas.to_csv(
        "relatorio_vendas.csv",
        index=False
    )

    print("Arquivos exportados com sucesso!")
import pandas as pd

def extract():
    clientes = pd.read_csv('clientes.csv')
    produtos = pd.read_csv('produtos.csv')
    vendas = pd.read_csv('vendas.csv')

    return clientes, produtos, vendas
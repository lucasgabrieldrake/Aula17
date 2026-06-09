from sqlalchemy import create_engine
import pandas as pd

user = 'root'
password = ''
host = 'localhost'
database = 'bd_base_pedidos'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

try:
    df_clientes = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)

except Exception as e:
    print(f'Erro de conexão: {e}')

try:
    df_merge1 = pd.merge(df_clientes, df_pedidos, on='codigo_cliente')
    df_merge2 = pd.merge(df_merge1, df_itens, on='codigo_pedido')
    df_dados = pd.merge(df_merge2, df_produtos, on='codigo_produto')

    df_dados_query = df_dados.query('cidade == "Sao Paulo" or cidade == "Curitiba"')
    
    print('\nRelatório de pedidos por clientes de São Paulo:')
    
    print(df_dados_query[
        [
            'nome', 'sobrenome', 'cidade',
            'codigo_pedido', 'data_pedido',
            'produto',
            'valor'
        ]
    ]
    )

except Exception as e:
    print(f'Erro: {e}')
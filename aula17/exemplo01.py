from sqlalchemy import create_engine
import pandas as pd

# variáveis de conexão
host = 'localhost'
user = 'root'
password = ''
database = 'bd_biblioteca04'

# URL de conexão
engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

# Obtendo os dados do banco
try:
    # lendo as tabelas
    df_alugados = pd.read_sql('tb_alugados', engine)
    df_itens_alugados = pd.read_sql('tb_itens_alugados', engine)
    df_livros = pd.read_sql('tb_livros', engine)
    df_usuarios = pd.read_sql('tb_usuarios', engine)
    
except Exception as e:
    print(f'Erro na conexão: {e}')

# Relacionando os dataframes
try:
    df_merge1 = pd.merge(df_livros, df_itens_alugados, on='id_livro')
    df_merge2 = pd.merge(df_merge1, df_alugados, on='id_aluguel' )
   
    # quando os nomes das séries forem diferentes
    # df_merge2 = pd.merge(df_merge1, df_alugados, left_on='codigo_livro', right_on='livro_codigo')
    
    df_dados = pd.merge(df_merge2, df_usuarios, on='id_usuario')
    # print(df_dados)

    # & = AND, | = OR
    # filtro = (
    #     (df_dados['data_devolucao'] >= '2024-11-01') &
    #     (df_dados['data_devolucao'] <= '2024-11-30')
    # )

    # df_novembro = df_dados[filtro]

    df_novembro = df_dados.query(
        'data_devolucao >= "2024-11-01" and ' \
        'data_devolucao <= "2024-11-30"'
    )
     
    print('\nRelatório de livros alugados em novembro:')

    print(
        df_novembro[
            [
                'id_usuario', 'nome', 'cidade',
                'id_aluguel', 'data_aluguel', 'data_devolucao', 'valor',
                'titulo'
            ]
        ]
    )

except Exception as e:
    print(f'Erro ao relacionar os dados: {e}')
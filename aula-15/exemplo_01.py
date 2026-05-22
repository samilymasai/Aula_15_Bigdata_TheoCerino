print('MANO')

from sqlalchemy import create_engine
import pandas as pd

host = 'localhost'
user = 'root'
password = ''
database = 'bd_mod2_aula04'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

query = 'SELECT produto, `preço unitario` FROM cadastro_produtos'

df_produtos = pd.read_sql(query , engine)
print(df_produtos)

# pip install sqlAlchemy pymysql
import sys 
import pandas as pd 

month = int(sys.argv[1])

df = pd.DataFrame({'day': [1,2], 'num_passengers': [12,13]})
df['month'] = month

print(df.head(5))
df.to_parquet(f'output_{month}.parquet')

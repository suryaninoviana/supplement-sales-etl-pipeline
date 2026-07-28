from pymongo import MongoClient
import pandas as pd
from datetime import datetime
client = MongoClient('mongodb+srv://mongodb:mongodb@yana.8uqdehg.mongodb.net/')
## IMPORT DATA TO MONGODB
client.list_database_names()
df = pd.read_csv('transform_csv.csv')
df = df[['Date', 'Category', 'Units Sold', 'Price', 'Revenue', 'Discount', 'Units Returned', 'Location', 'Platform']]
df.head()
document_list = df.to_dict(orient='records')
document_list
import numpy as np
client['sales_db']['transactions'].insert_many(document_list)

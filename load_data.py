from pymongo import MongoClient
import pandas as pd
client=MongoClient("mongodb://localhost:27017/")
database=client["supply_chain_db"]
collection=database["sales_data"]
df=pd.read_csv("D:\\sales_forecasting\\supply_chain_data_updated.csv")
# previous data is deleted.
collection.delete_many({})
data=df.to_dict(orient="records")
collection.insert_many(data)
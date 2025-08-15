from pathlib import Path
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder
import warnings
import numpy as np
def recommend(vectors, index):
    distances = []
    vector1 = vectors[index]
    for vector2 in vectors:
        distance = (np.sum((vector1-vector2)**2))**0.5
        distances.append(distance)
    distances = list(enumerate(distances))    
    distances = sorted(distances,key=lambda x:x[1])
    return distances[1:6]    

warnings.filterwarnings("ignore")
root_dir = Path(__file__).parent
pd.set_option("display.max_columns",None)
pd.set_option('future.no_silent_downcasting', True)
df = pd.read_csv(root_dir/"zomato-ml.csv")
# df.set_index("Restaurant ID",inplace=True)
country = pd.read_excel(root_dir/"Country-Code.xlsx")
df = pd.merge(left=df,right=country,how="left")
df.replace({"Yes":1,"No":0},inplace=True)
df.fillna("American",inplace=True)  #all missing restaurants were american
# df = df[["City","Cuisines","Is delivering now","New Price Range Num","Switch to order menu","Country","Has Table booking","Has Online delivery","Restaurant ID","Restaurant Name"]]
df["Cuisines"] = df["Cuisines"].str.split(",").apply(lambda x: [y.strip() for y in x])
cuisines_all = df["Cuisines"].tolist()
cuisines = list(set([y for x in cuisines_all for y in x]))
for i in cuisines:
    df[i] = df["Cuisines"].apply(lambda x : 0 if i not in x else 1)
df = df.copy()    
df["Cuisine Vector"] = df[cuisines].values.tolist()

ord = OrdinalEncoder()
df["Country_encoded"] = (ord.fit_transform(df[["Country",]]).astype(dtype=int))**0.01
df["City_encoded"] = ord.fit_transform(df[["City",]]).astype(dtype=int) * 0.01
df["Location Vector"] = df["Country_encoded"]+df["City_encoded"]
df.drop(columns=cuisines,inplace=True)
df["Vector"] = df.apply(lambda row:[row["Location Vector"]]+row["Cuisine Vector"]+[row["Is delivering now"],row["New Price Range Num"],row["Switch to order menu"],row["Has Table booking"],row["Has Online delivery"]],axis=1).apply(lambda x: np.array(x))
df = df[["Restaurant ID","Restaurant Name","Locality Verbose","Vector"]]
vectors = np.stack(df["Vector"].values)



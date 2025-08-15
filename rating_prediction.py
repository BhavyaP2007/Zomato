import pandas as pd
from pathlib import Path
import torch
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
torch.manual_seed(42)
root_dir = Path(__file__).parent
pd.set_option("display.max_columns",None)
pd.set_option('future.no_silent_downcasting', True)
df = pd.read_csv(root_dir/"zomato-ml.csv")
df["Cuisines"] = df["Cuisines"].fillna("").str.split(",").apply(lambda x: [y.strip() for y in x]).apply(lambda x:[y for y in x if y!=""])
df["Num_Cuisines"] = df["Cuisines"].apply(lambda x: len(x))
df.replace({"Yes":1,"No":0},inplace=True)
df = df.loc[(df["Votes"]>=20) & (df["Aggregate rating"]!=0)]
x = df[["Cost For Two in Dollars","Has Online delivery","Has Table booking","Is delivering now","New Price Range Num","Switch to order menu","Num_Cuisines"]]
y = df["Aggregate rating"]
# print(x.isna().sum())
# print(y.isna().sum())
x = x.to_numpy(dtype="float32")
X_tensor = torch.from_numpy(x)
y = y.to_numpy(dtype="float32")
y_tensor = torch.from_numpy(y)
print(X_tensor.shape)
print(y_tensor.shape)
X_train,X_test,y_train,y_test = train_test_split(X_tensor,y_tensor,test_size=0.2,random_state=42)
y_train = y_train.unsqueeze(dim=1)
y_test = y_test.unsqueeze(dim=1)
print(X_train.shape,X_test.shape,y_train.shape,y_test.shape)
class Regression(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.model = torch.nn.Sequential(
            torch.nn.Linear(7,32),
            torch.nn.ReLU(),
            torch.nn.Linear(32,128),
            torch.nn.ReLU(),
            torch.nn.Linear(128,256),
            torch.nn.ReLU(),
            torch.nn.Linear(256,64),
            torch.nn.ReLU(),
            torch.nn.Linear(64,32),
            torch.nn.ReLU(),
            torch.nn.Linear(32,1)
        )    
    def forward(self,x):
        return self.model(x)
model_rating = Regression()
model_rating.load_state_dict(torch.load(root_dir/"params.pt"))
loss_fn = torch.nn.MSELoss()   
optimizer = torch.optim.Adam(params=model_rating.parameters(),lr=0.001)
# epochs = 1500
# for i in range(epochs):
#     model_rating.train()
#     X_predict = model_rating(X_train)
#     loss = loss_fn(X_predict,y_train)
#     optimizer.zero_grad()
#     loss.backward()
#     optimizer.step()
#     if i%50==0:
#         print("Loss :",loss)
torch.save(obj=model_rating.state_dict(),f=root_dir/"params.pt")
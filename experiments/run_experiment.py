from src.data_generator import generate_data
from src.preprocessing import prepare
from src.baseline import train
from src.model import FairCounterfactualModel
from src.evaluation import evaluate

df=generate_data()
Xtr,Xte,ytr,yte=prepare(df)

base=train(Xtr,ytr)
fair=FairCounterfactualModel(base)

print(evaluate(base,Xte,yte))
print(evaluate(fair,Xte,yte))

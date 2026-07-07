from sklearn.metrics import accuracy_score,f1_score

def counterfactual_gap(model,X):
    a=X.copy()
    b=X.copy()
    b["group"]=1-b["group"]
    return abs(model.predict(a)-model.predict(b)).mean()

def evaluate(model,X,y):
    p=model.predict(X)
    return {"accuracy":accuracy_score(y,p),
    "f1":f1_score(y,p),
    "counterfactual_gap":counterfactual_gap(model,X)}

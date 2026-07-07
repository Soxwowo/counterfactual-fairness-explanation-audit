class FairCounterfactualModel:
    def __init__(self,base):
        self.base=base

    def predict(self,X):
        X=X.copy()
        X["group"]=0
        return self.base.predict(X)

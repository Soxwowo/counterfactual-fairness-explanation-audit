from sklearn.linear_model import LogisticRegression

def train(X,y):
    m=LogisticRegression(max_iter=1000)
    m.fit(X,y)
    return m

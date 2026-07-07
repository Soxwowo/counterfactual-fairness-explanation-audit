from sklearn.model_selection import train_test_split

def prepare(df):
    X=df.drop(columns=["label"])
    y=df["label"]
    return train_test_split(X,y,test_size=.3,random_state=42)

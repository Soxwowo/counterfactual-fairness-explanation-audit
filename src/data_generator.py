import numpy as np
import pandas as pd

def generate_data(n=3000):
    np.random.seed(42)
    group=np.random.randint(0,2,n)
    income=np.random.normal(50000,10000,n)
    education=np.random.normal(14,2,n)
    experience=np.random.normal(8,3,n)
    score=0.00005*income+0.25*education+0.1*experience-0.5*group
    p=1/(1+np.exp(-score+3))
    y=np.random.binomial(1,p)
    return pd.DataFrame({"income":income,"education":education,
    "experience":experience,"group":group,"label":y})

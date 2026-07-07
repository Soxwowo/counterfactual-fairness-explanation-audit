import matplotlib.pyplot as plt

def plot(values):
    plt.bar(values.keys(),values.values())
    plt.savefig("outputs/result.png")

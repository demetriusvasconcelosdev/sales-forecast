import numpy as np
import pandas as pd

targets = ["sales"]


def demo():
    rng = np.random.default_rng(42)
    df = pd.DataFrame({"month": np.arange(1, 37)})
    score = df.eval("1200+45*month") + rng.normal(0, 40, len(df))
    df["sales"] = score
    return df


def load(path=None):
    df = pd.read_csv(path) if path else demo()
    df = df.dropna(subset=targets).drop_duplicates()
    x = df.drop(columns=targets)
    y = df[targets] if len(targets) > 1 else df[targets[0]]
    return x, y

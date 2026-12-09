import numpy as np
import pandas as pd

from .domain import targets, split_observations


def demo():
    rng = np.random.default_rng(42)
    df = pd.DataFrame({"month": np.arange(1, 37)})
    score = df.eval("1200+45*month") + rng.normal(0, 40, len(df))
    df["sales"] = score
    return df


def load(path=None):
    df = pd.read_csv(path) if path else demo()
    return split_observations(df)

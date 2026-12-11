from sklearn.feature_selection import SelectKBest, f_regression


def build_selector(k):
    if k == "all":
        return "passthrough"
    return SelectKBest(f_regression, k=k)

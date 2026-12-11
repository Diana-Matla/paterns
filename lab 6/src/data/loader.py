import pandas as pd
from sklearn.datasets import fetch_openml

from src.config import ROOT


def load_data(settings):
    path = ROOT / settings["csv_path"]
    if path.exists():
        data = pd.read_csv(path)
    else:
        data = fetch_openml(name=settings["openml_name"], as_frame=True).frame
    data = data.rename(columns={"1stFlrSF": "FirstFlrSF"})
    return data.drop(columns=["Id"], errors="ignore")

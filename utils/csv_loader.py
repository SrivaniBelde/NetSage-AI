import pandas as pd


class CSVLoader:

    def __init__(self, path):
        self.path = path

    def load(self):
        return pd.read_csv(self.path)

    def total_cases(self):
        return len(self.load())

    def issue_types(self):
        return list(self.load()["Concept"].unique())

    def severity_distribution(self):
        return self.load()["Severity"].value_counts().to_dict()
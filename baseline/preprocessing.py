import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import MinMaxScaler

class ClinicalPreprocessor(BaseEstimator, TransformerMixin):
    def __init__(self, random_state=42):
        self.random_state = random_state
        self.scaler = MinMaxScaler()
        self.cat_cols = []
        self.num_cols = []
        self.encoded_feature_names = []

    def fit(self, X, y=None):
        if not isinstance(X, pd.DataFrame):
            X = pd.DataFrame(X)
        self.cat_cols = X.select_dtypes(include=['object', 'category']).columns.tolist()
        self.num_cols = X.select_dtypes(include=[np.number]).columns.tolist()
        if len(self.num_cols) > 0:
            self.scaler.fit(X[self.num_cols])
        dummy_df = pd.get_dummies(X, columns=self.cat_cols, drop_first=True)
        self.encoded_feature_names = dummy_df.columns.tolist()
        return self

    def transform(self, X):
        if not isinstance(X, pd.DataFrame):
            X = pd.DataFrame(X)
        X_trans = X.copy()
        if len(self.num_cols) > 0:
            X_trans[self.num_cols] = self.scaler.transform(X_trans[self.num_cols])
        X_trans = pd.get_dummies(X_trans, columns=self.cat_cols, drop_first=True)
        X_trans = X_trans.reindex(columns=self.encoded_feature_names, fill_value=0)
        for col in X_trans.select_dtypes(include=['bool']).columns:
            X_trans[col] = X_trans[col].astype(float)
        return X_trans.values.astype(float)
import pandas as pd
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)

class DataProcessor:
    def __init__(self, source_path):
        self.source_path = source_path
        self.data = None
    
    def load(self):
        self.data = pd.read_csv(self.source_path)
        return self.data
    
    def clean(self):
        self.data = self.data.drop_duplicates()
        for col in self.data.select_dtypes(include=[np.number]).columns:
            self.data[col] = self.data[col].fillna(self.data[col].median())
        return self.data
    
    def save(self, output_path):
        self.data.to_csv(output_path, index=False)

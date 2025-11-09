import pandas as pd
import numpy as np
from typing import List, Dict
from sklearn.metrics import classification_report, confusion_matrix
import json

class DataProcessor:
    def __init__(self):
        pass
    
    def save_results(self, tickets: List[Dict], filename: str = "classification_results.csv"):
        """Save classification results to CSV"""
        df = pd.DataFrame(tickets)
        
        # Reorder columns for better readability
        columns = ['key', 'summary', 'predicted_category', 'confidence', 
                  'issue_type', 'status', 'assignee', 'created', 'url']
        
        # Add remaining columns
        remaining_cols = [col for col in df.columns if col not in columns]
        columns.extend(remaining_cols)
        
        df = df[columns]
        df.to_csv(f"outputs/{filename}", index=False)
        return df
    
    def generate_report(self, df: pd.DataFrame) -> Dict:
        """Generate comprehensive classification report"""
        report = {
            'summary': {
                'total_tickets': len(df),
                'classified_tickets': len(df[df['predicted_category'] != 'uncategorized']),
                'categories_distribution': df['predicted_category'].value_counts().to_dict(),
                'average_confidence': df['confidence'].mean()
            },
            'by_issue_type': df.groupby('issue_type')['predicted_category'].value_counts().unstack(fill_value=0).to_dict(),
            'by_status': df.groupby('status')['predicted_category'].value_counts().unstack(fill_value=0).to_dict()
        }
        
        # Save report
        with open('outputs/classification_report.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        return report
    
    def export_for_training(self, df: pd.DataFrame, filename: str = "training_data.csv"):
        """Export data for model training"""
        training_df = df[['summary', 'description', 'predicted_category', 'confidence']]
        training_df = training_df[training_df['confidence'] > 0.7]  # High confidence examples
        
        training_df.to_csv(f"data/{filename}", index=False)
        return training_df
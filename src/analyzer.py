import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from fpdf import FPDF

class DataAnalyzer:
    """
    A professional data analysis tool for quick insights and visualizations.
    """
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.load_data()

    def load_data(self):
        """Load data from CSV or Excel files."""
        ext = os.path.splitext(self.file_path)[1].lower()
        try:
            if ext == '.csv':
                self.df = pd.read_csv(self.file_path)
            elif ext in ['.xls', '.xlsx']:
                self.df = pd.read_excel(self.file_path)
            else:
                raise ValueError(f"Unsupported file format: {ext}")
            print(f"Successfully loaded data from {self.file_path}")
        except Exception as e:
            print(f"Error loading data: {e}")

    def get_summary(self):
        """Generate a statistical summary of the dataset."""
        if self.df is None:
            return "No data loaded."
        
        summary = {
            "shape": self.df.shape,
            "columns": self.df.columns.tolist(),
            "missing_values": self.df.isnull().sum().to_dict(),
            "data_types": self.df.dtypes.to_dict(),
            "description": self.df.describe().to_dict()
        }
        return summary

    def plot_correlation(self, output_path='correlation_matrix.png'):
        """Generate and save a correlation heatmap."""
        if self.df is None:
            return
        
        plt.figure(figsize=(12, 8))
        numeric_df = self.df.select_dtypes(include=[np.number])
        sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
        plt.title('Correlation Matrix')
        plt.savefig(output_path)
        plt.close()
        print(f"Correlation matrix saved to {output_path}")

    def plot_distributions(self, output_dir='plots'):
        """Generate distribution plots for numeric columns."""
        if self.df is None:
            return
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            plt.figure(figsize=(10, 6))
            sns.histplot(self.df[col], kde=True)
            plt.title(f'Distribution of {col}')
            plt.savefig(os.path.join(output_dir, f'{col}_distribution.png'))
            plt.close()
        print(f"Distribution plots saved to {output_dir}/")

    def generate_pdf_report(self, output_path='data_report.pdf'):
        """Generate a comprehensive PDF report of the data analysis."""
        if self.df is None:
            return
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(200, 10, txt="Data Analysis Report", ln=True, align='C')
        
        # Summary Section
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(200, 10, txt="1. Dataset Summary", ln=True, align='L')
        pdf.set_font("Arial", '', 10)
        pdf.cell(200, 10, txt=f"Rows: {self.df.shape[0]}, Columns: {self.df.shape[1]}", ln=True)
        
        # Correlation Matrix
        self.plot_correlation('temp_corr.png')
        pdf.add_page()
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(200, 10, txt="2. Correlation Matrix", ln=True, align='L')
        pdf.image('temp_corr.png', x=10, y=30, w=180)
        
        pdf.output(output_path)
        if os.path.exists('temp_corr.png'):
            os.remove('temp_corr.png')
        print(f"PDF report generated: {output_path}")

if __name__ == "__main__":
    # Example usage
    # Create a dummy dataset for demonstration
    data = {
        'Age': [25, 30, 35, 40, 45, 50, 55, 60],
        'Salary': [50000, 60000, 70000, 80000, 90000, 100000, 110000, 120000],
        'Experience': [2, 5, 8, 12, 15, 20, 25, 30],
        'Score': [85, 88, 92, 80, 95, 90, 87, 91]
    }
    dummy_df = pd.DataFrame(data)
    dummy_df.to_csv('sample_data.csv', index=False)
    
    analyzer = DataAnalyzer('sample_data.csv')
    print(analyzer.get_summary())
    analyzer.plot_correlation()
    analyzer.plot_distributions()

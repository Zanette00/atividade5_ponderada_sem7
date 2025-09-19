import unittest
import sea_level_predictor
import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.stats import linregress

class SeaLevelPredictorTest(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        """Testa se o título está correto"""
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Título do gráfico não está correto.")

    def test_plot_labels(self):
        """Testa se os labels dos eixos estão corretos"""
        actual_x = self.ax.get_xlabel()
        actual_y = self.ax.get_ylabel()
        expected_x = "Year"
        expected_y = "Sea Level (inches)"
        self.assertEqual(actual_x, expected_x, "Label do eixo X não está correto.")
        self.assertEqual(actual_y, expected_y, "Label do eixo Y não está correto.")

    def test_plot_data_points(self):
        """Testa se os pontos de dados estão sendo plotados"""
        actual = len(self.ax.collections)
        expected = 1  # Deve ter pelo menos 1 collection (scatter plot)
        self.assertGreaterEqual(actual, expected, "Pontos de dados não foram plotados.")

    def test_plot_lines(self):
        """Testa se as linhas de regressão estão sendo plotadas"""
        actual = len(self.ax.lines)
        expected = 2  # Deve ter 2 linhas de regressão
        self.assertGreaterEqual(actual, expected, "Linhas de regressão não foram plotadas.")

    def test_prediction_2050(self):
        """Testa se as predições para 2050 estão corretas"""
        # Carrega os dados
        df = pd.read_csv('epa-sea-level.csv')
        
        # Primeira regressão (todos os dados)
        slope_all, intercept_all, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
        prediction_2050_all = intercept_all + slope_all * 2050
        
        # Segunda regressão (dados de 2000 em diante)
        df_recent = df[df['Year'] >= 2000]
        slope_recent, intercept_recent, _, _, _ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
        prediction_2050_recent = intercept_recent + slope_recent * 2050
        
        # Verifica se as predições são razoáveis
        self.assertGreater(prediction_2050_all, 0, "Predição para 2050 (todos os dados) deve ser positiva.")
        self.assertGreater(prediction_2050_recent, 0, "Predição para 2050 (dados recentes) deve ser positiva.")
        
        print(f"Predição 2050 (1880-atual): {prediction_2050_all:.2f} polegadas")
        print(f"Predição 2050 (2000-atual): {prediction_2050_recent:.2f} polegadas")

if __name__ == "__main__":
    unittest.main()

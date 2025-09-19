import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

def draw_plot():
    # Lê os dados do CSV
    df = pd.read_csv('epa-sea-level.csv')
    
    # Cria o gráfico de dispersão
    plt.figure(figsize=(12, 8))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.6, s=30)
    
    # Primeira linha de regressão - todos os dados (1880-2050)
    slope_all, intercept_all, r_value_all, p_value_all, std_err_all = linregress(
        df['Year'], df['CSIRO Adjusted Sea Level']
    )
    
    # Cria array de anos estendido até 2050
    years_extended = np.arange(1880, 2051)
    
    # Calcula os valores preditos para a primeira linha
    sea_levels_pred_all = intercept_all + slope_all * years_extended
    
    # Plota a primeira linha de regressão
    plt.plot(years_extended, sea_levels_pred_all, 'r-', 
             label=f'Linha de ajuste 1880-2050: y = {slope_all:.4f}x + {intercept_all:.2f}')
    
    # Segunda linha de regressão - apenas dados de 2000 em diante
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(
        df_recent['Year'], df_recent['CSIRO Adjusted Sea Level']
    )
    
    # Cria array de anos para a segunda linha (2000-2050)
    years_recent_extended = np.arange(2000, 2051)
    
    # Calcula os valores preditos para a segunda linha
    sea_levels_pred_recent = intercept_recent + slope_recent * years_recent_extended
    
    # Plota a segunda linha de regressão
    plt.plot(years_recent_extended, sea_levels_pred_recent, 'g-', 
             label=f'Linha de ajuste 2000-2050: y = {slope_recent:.4f}x + {intercept_recent:.2f}')
    
    # Configurações do gráfico
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Ajusta os limites dos eixos
    plt.xlim(1875, 2055)
    plt.ylim(-1, max(sea_levels_pred_all[-1], sea_levels_pred_recent[-1]) + 1)
    
    # Salva o gráfico
    plt.savefig('sea_level_plot.png', dpi=300, bbox_inches='tight')
    
    return plt.gca()

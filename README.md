# Sea Level Predictor

Este projeto analisa dados de mudança do nível do mar global desde 1880 e usa os dados para prever a mudança do nível do mar até o ano 2050.

## Descrição

O projeto utiliza dados históricos da EPA (Environmental Protection Agency) dos Estados Unidos para:

1. **Visualizar dados históricos**: Criar um gráfico de dispersão dos dados de mudança do nível do mar desde 1880
2. **Análise de tendência completa**: Calcular e plotar uma linha de regressão linear usando todos os dados (1880-2050)
3. **Análise de tendência recente**: Calcular e plotar uma segunda linha de regressão usando apenas dados de 2000 em diante
4. **Predições para 2050**: Mostrar as predições para o nível do mar em 2050 baseadas em ambas as análises

## Funcionalidades Implementadas

- ✅ Importação de dados usando Pandas
- ✅ Criação de gráfico de dispersão com Matplotlib
- ✅ Cálculo de regressão linear para período completo (1880-atual)
- ✅ Cálculo de regressão linear para período recente (2000-atual)
- ✅ Projeções até 2050
- ✅ Formatação adequada do gráfico (labels, título, legenda)
- ✅ Salvamento da imagem gerada
- ✅ Testes unitários completos

## Arquivos do Projeto

- `sea_level_predictor.py`: Código principal com a função `draw_plot()`
- `epa-sea-level.csv`: Dataset com dados históricos de mudança do nível do mar
- `main.py`: Arquivo para testar o código
- `test_module.py`: Testes unitários
- `requirements.txt`: Dependências do projeto
- `sea_level_plot.png`: Gráfico gerado (criado automaticamente)

## Como Executar

1. **Instalar dependências**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Executar o projeto**:
   ```bash
   python main.py
   ```

3. **Executar apenas os testes**:
   ```bash
   python test_module.py
   ```

## Dependências

- pandas >= 1.3.0
- matplotlib >= 3.3.0
- numpy >= 1.20.0
- scipy >= 1.7.0

## Resultados

O projeto gera:

- **Gráfico de dispersão** mostrando dados históricos
- **Linha de regressão azul** (1880-2050): Tendência de longo prazo
- **Linha de regressão verde** (2000-2050): Tendência recente acelerada
- **Predições para 2050**:
  - Baseada em dados completos (1880-atual): ~3.65 polegadas
  - Baseada em dados recentes (2000-atual): ~4.85 polegadas

## Interpretação dos Resultados

A diferença entre as duas predições mostra que a taxa de aumento do nível do mar acelerou significativamente desde o ano 2000, o que é consistente com o aquecimento global e mudanças climáticas observadas nas últimas décadas.

## Fonte dos Dados

Global Average Absolute Sea Level Change, 1880-2014 da US Environmental Protection Agency usando dados de CSIRO, 2015; NOAA, 2015.

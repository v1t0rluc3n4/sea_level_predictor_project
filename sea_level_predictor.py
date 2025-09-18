import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Importar os dados
    df = pd.read_csv("epa-sea-level.csv")

    # Criar o scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Primeira linha de melhor ajuste (dados completos)
    slope, intercept, r_value, p_value, std_err = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_extended = range(1880, 2051)
    plt.plot(years_extended, intercept + slope * pd.Series(years_extended), "r", label="Best fit line (1880-2050)")

    # Segunda linha de melhor ajuste (ano >= 2000)
    df_recent = df[df["Year"] >= 2000]
    slope2, intercept2, r_value2, p_value2, std_err2 = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    years_recent = range(2000, 2051)
    plt.plot(years_recent, intercept2 + slope2 * pd.Series(years_recent), "green", label="Best fit line (2000-2050)")

    # Títulos e rótulos
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()

    # Salvar imagem
    plt.savefig("sea_level_plot.png")
    return plt.gca()

import pandas as pd

# ------------ Tiempo de Lyapunov ------------
# Para el clima, se estima aproximadamente en un rango de 10 - 15 días, en segundos:
t_Lyapunov = 15.0 * (3600.0 * 24.0)     # Para 15 días (2 semanas)

# ------------ Datos meteorológicos Nasa -----------------
df_nasa = pd.read_csv('data_nasa.csv', sep=',', skiprows=14)

df_nasa['valid_time'] = pd.to_datetime(
    df_nasa[['YEAR', 'MO', 'DY', 'HR']].rename(
        columns={'YEAR': 'year', 'MO': 'month', 'DY': 'day', 'HR': 'hour'})
    )

df_nasa = df_nasa.drop(columns=['YEAR', 'MO', 'DY', 'HR'])
df_nasa.insert(0, 'valid_time', df_nasa.pop('valid_time'))

t0 = df_nasa['valid_time'][0]

# Columnas de tiempo en segundos y en tiempos de Lyapunov
df_nasa['time_in_sec'] = (df_nasa['valid_time'] - t0).dt.total_seconds()
df_nasa['time_lyapunov'] = df_nasa['time_in_sec'] / t_Lyapunov

# ----------- Datos meteorológicos SIATA ------------------
df_01 = pd.read_csv('Estacion_meteorologica_68_2023_01.csv', sep=',')
df_02 = pd.read_csv('Estacion_meteorologica_68_2023_02.csv', sep=',')

# Concatenar dataframes
data = pd.concat([df_01, df_02], axis=0, ignore_index=True)
df_siata = data.drop(columns=['codigo', 'calidad'])
df_siata = df_siata.rename(columns={'fecha_hora': 'valid_time', 'p':'precipitacion', 
            'h': 'humedad_relativa', 't':'temperatura', 'pr':'presion'})

df_siata['valid_time'] = pd.to_datetime(df_siata['valid_time'])

t0 = df_siata['valid_time'][0]

# Columna de tiempo en segundos
df_siata['time_in_sec'] = (df_siata['valid_time'] - t0).dt.total_seconds()


# ---------------- Importar a xlsx -----------------------
df_nasa.to_excel('data_nasa_2024.xlsx', float_format="%.4f")
df_siata.to_excel('data_medellin_2023.xlsx', float_format="%.4f")


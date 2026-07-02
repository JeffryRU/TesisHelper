# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
from scipy import stats

def run_analysis():
    excel_file = 'Evaluación de Usabilidad y Aceptación Tecnológica del OVA de Machine Learning  (respuestas).xlsx'
    print(f'Leyendo archivo: {excel_file}...')
    df = pd.read_excel(excel_file)
    
    sus_cols = [f'SUS - {i}' for i in range(1, 11)]
    up_cols = [f'UP - {i}' for i in range(1, 7)]
    fup_cols = [f'FUP - {i}' for i in range(1, 7)]
    iu_cols = [f'IU - {i}' for i in range(1, 4)]
    
    # Cálculo del puntaje SUS según fórmula estándar de Brooke (1996)
    def calc_sus(row):
        score = 0
        for i in range(1, 11):
            val = row[f'SUS - {i}']
            if i % 2 == 1:
                score += (val - 1)
            else:
                score += (5 - val)
        return score * 2.5

    df['SUS_score'] = df.apply(calc_sus, axis=1)
    df['UP_mean'] = df[up_cols].mean(axis=1)
    df['FUP_mean'] = df[fup_cols].mean(axis=1)
    df['IU_mean'] = df[iu_cols].mean(axis=1)
    df['SUS_std'] = df[sus_cols].std(axis=1)
    
    # 1. Confiabilidad (Alfa de Cronbach)
    def cronbach_alpha(df_items):
        df_items = df_items.dropna()
        item_vars = df_items.var(ddof=1)
        t_var = df_items.sum(axis=1).var(ddof=1)
        n_items = df_items.shape[1]
        return (n_items / (n_items - 1)) * (1 - (item_vars.sum() / t_var))
        
    sus_recoded = df[sus_cols].copy()
    for i in range(1, 11):
        col = f'SUS - {i}'
        if i % 2 == 0:
            sus_recoded[col] = 6 - sus_recoded[col]
            
    alpha_sus = cronbach_alpha(sus_recoded)
    alpha_up = cronbach_alpha(df[up_cols])
    alpha_fup = cronbach_alpha(df[fup_cols])
    alpha_iu = cronbach_alpha(df[iu_cols])
    alpha_tam = cronbach_alpha(df[up_cols + fup_cols + iu_cols])
    
    print('\n=== 1. ANÁLISIS DE CONFIABILIDAD (ALFA DE CRONBACH) ===')
    print(f'Alfa de Cronbach SUS (10 ítems recodificados): {alpha_sus:.4f}')
    print(f'Alfa de Cronbach TAM - Utilidad Percibida (UP, 6 ítems): {alpha_up:.4f}')
    print(f'Alfa de Cronbach TAM - Facilidad de Uso (FUP, 6 ítems): {alpha_fup:.4f}')
    print(f'Alfa de Cronbach TAM - Intención de Uso (IU, 3 ítems): {alpha_iu:.4f}')
    print(f'Alfa de Cronbach TAM Global (15 ítems): {alpha_tam:.4f}')
    
    # 2. Análisis Descriptivo General
    print('\n=== 2. ESTADÍSTICA DESCRIPTIVA GENERAL (N = 12) ===')
    for metric in ['SUS_score', 'UP_mean', 'FUP_mean', 'IU_mean']:
        mean_val = df[metric].mean()
        std_val = df[metric].std()
        min_val = df[metric].min()
        max_val = df[metric].max()
        print(f'{metric:10s} -> Media = {mean_val:.4f}, Desv. Est. = {std_val:.4f}, Mín = {min_val:.2f}, Máx = {max_val:.2f}')
        
    # 3. Análisis Descriptivo por Ítem
    print('\n=== 3. ANÁLISIS POR ÍTEM ===')
    print('\n--- SUS Items ---')
    for i, col in enumerate(sus_cols):
        print(f'{col}: Media = {df[col].mean():.2f}, Desv. Est. = {df[col].std():.2f}')
    print('\n--- TAM UP Items ---')
    for i, col in enumerate(up_cols):
        print(f'{col}: Media = {df[col].mean():.2f}, Desv. Est. = {df[col].std():.2f}')
    print('\n--- TAM FUP Items ---')
    for i, col in enumerate(fup_cols):
        print(f'{col}: Media = {df[col].mean():.2f}, Desv. Est. = {df[col].std():.2f}')
    print('\n--- TAM IU Items ---')
    for i, col in enumerate(iu_cols):
        print(f'{col}: Media = {df[col].mean():.2f}, Desv. Est. = {df[col].std():.2f}')
        
    # 4. Análisis Inferencial (Prueba t de una muestra, cola derecha)
    print('\n=== 4. ANÁLISIS INFERENCIAL (PRUEBA T DE UNA MUESTRA, COLA DERECHA) ===')
    
    # Contraste de SUS contra valor paramétrico de 80.0
    t_sus, p_sus = stats.ttest_1samp(df['SUS_score'], 80.0, alternative='greater')
    print(f'SUS (H0: media <= 80.0): t = {t_sus:.4f}, p-valor = {p_sus:.6f}')
    
    # Contraste de UP contra valor paramétrico de 3.5
    t_up, p_up = stats.ttest_1samp(df['UP_mean'], 3.5, alternative='greater')
    print(f'UP  (H0: media <= 3.5):  t = {t_up:.4f}, p-valor = {p_up:.6f}')
    
    # Contraste de FUP contra valor paramétrico de 3.5
    t_fup, p_fup = stats.ttest_1samp(df['FUP_mean'], 3.5, alternative='greater')
    print(f'FUP (H0: media <= 3.5):  t = {t_fup:.4f}, p-valor = {p_fup:.6f}')
    
    # Contraste de IU contra valor paramétrico de 3.5
    t_iu, p_iu = stats.ttest_1samp(df['IU_mean'], 3.5, alternative='greater')
    print(f'IU  (H0: media <= 3.5):  t = {t_iu:.4f}, p-valor = {p_iu:.6f}')

if __name__ == "__main__":
    run_analysis()

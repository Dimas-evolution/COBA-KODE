# =================================================================
# COPYRIGHT (C) 2024 - KELOMPOK 13
# PROJECT: DETEKSI OTOMATIS POLA INVERTED HEAD AND SHOULDERS
# VERSION: v2.1 (Terminal Edition)
# =================================================================

import yfinance as yf
import pandas as pd
import numpy as np
from scipy.signal import argrelextrema
import matplotlib.pyplot as plt
import matplotlib

# Memaksa jendela grafik muncul secara interaktif
matplotlib.use('TkAgg') 

def print_menu():
    # Header ASCII Art KELOMPOK 13
    print("\033[96m" + r"""
     ██╗  ██╗███████╗██╗      ██████╗ ███╗   ███╗██████╗  ██████╗ ██╗  ██╗    ██╗██████╗ 
     ██║ ██╔╝██╔════╝██║     ██╔═══██╗████╗ ████║██╔══██╗██╔═══██╗██║ ██╔╝   ███║╚════██╗
     █████╔╝ █████╗  ██║     ██║   ██║██╔████╔██║██████╔╝██║   ██║█████╔╝    ╚██║ █████╔╝
     ██╔═██╗ ██╔══╝  ██║     ██║   ██║██║╚██╔╝██║██╔═══╝ ██║   ██║██╔═██╗     ██║ ╚═══██╗
     ██║  ██╗███████╗███████╗╚██████╔╝██║ ╚═╝ ██║██║     ╚██████╔╝██║  ██╗    ██║██████╔╝
     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝ ╚═╝     ╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═╝    ╚═╝╚═════╝ 
    """ + "\033[0m")
    print(" \033[96mOfficial Terminal System - Kelompok 13\033[0m")
    print(" \033[90mAnalisis Teknis: Inverted Head and Shoulders Detection\033[0m")
    print("\033[96m" + "─" * 75 + "\033[0m")
    print(" \033[33m⚠ Gunakan tool ini untuk kepentingan akademis dan bertanggung jawab.\033[0m")
    print("\033[96m" + "─" * 75 + "\033[0m")

def running_model():
    print_menu()
    
    # --- INPUT TICKER ---
    print("\n \033[1m[ 1. PILIH TICKER ASET ]\033[0m")
    print(" 1. Masukkan Manual (Contoh: AAPL, BBCA.JK, ETH-USD)")
    print(" 2. Gunakan Default (BTC-USD)")
    pilih_ticker = input("\n Pilih [1/2] (1): ") or "1"
    
    if pilih_ticker == "1":
        ticker_input = input(" > Masukkan Kode Ticker: ").upper() or "BTC-USD"
    else:
        ticker_input = "BTC-USD"

    # --- INPUT SET TAHUN ---
    print("\n \033[1m[ 2. SET RENTANG TAHUN ]\033[0m")
    print(" 1. Jangka Pendek (1 Tahun)")
    print(" 2. Jangka Menengah (2 Tahun)")
    print(" 3. Jangka Panjang (5 Tahun)")
    pilih_tahun = input("\n Pilih [1/2/3] (1): ") or "1"
    
    mapping_tahun = {"1": "1y", "2": "2y", "3": "5y"}
    period_param = mapping_tahun.get(pilih_tahun, "1y")

    # --- PROSES DATA ---
    print(f"\n\033[94m[*] Kelompok 13 sedang mengambil data {ticker_input} ({period_param})...\033[0m")
    df = yf.download(ticker_input, period=period_param, interval="1d", progress=False)
    
    if df.empty:
        print("\033[91m[!] Error: Data tidak ditemukan oleh sistem Kelompok 13!\033[0m")
        return
    
    # Ambil data Close
    if isinstance(df.columns, pd.MultiIndex):
        prices = df['Close'][ticker_input].values
    else:
        prices = df['Close'].values
    prices = prices[~np.isnan(prices)]
    dates = df.index[-len(prices):]

    # --- ALGORITMA ---
    print("\033[94m[*] Menjalankan algoritma deteksi sinyal...\033[0m")
    min_idx = argrelextrema(prices, np.less, order=10)[0]
    patterns = []
    for i in range(len(min_idx) - 2):
        l_s, head, r_s = min_idx[i], min_idx[i+1], min_idx[i+2]
        if prices[head] < prices[l_s] and prices[head] < prices[r_s]:
            diff = abs(prices[l_s] - prices[r_s]) / max(prices[l_s], prices[r_s])
            if diff < 0.15: 
                patterns.append((l_s, head, r_s))

    # --- VISUALISASI ---
    print(f"\033[92m[+] Selesai! Kelompok 13 menemukan {len(patterns)} pola IH&S.\033[0m")
    
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(dates, prices, label='Harga Penutupan', color='#4a90e2', alpha=0.6, linewidth=1.5)
    
    config = [
        {"n": "LS", "c": "#ff9800", "o": (-15, -35)}, # Bahu Kiri
        {"n": "H",  "c": "#f44336", "o": (0, -45)},   # Kepala
        {"n": "RS", "c": "#4caf50", "o": (15, -35)}  # Bahu Kanan
    ]
    
    for p in patterns:
        for i, idx in enumerate(p):
            ax.scatter(dates[idx], prices[idx], color=config[i]["c"], s=130, edgecolors='black', zorder=5)
            ax.annotate(config[i]["n"], (dates[idx], prices[idx]),
                        textcoords="offset points", xytext=config[i]["o"],
                        ha='center', fontweight='bold', color=config[i]["c"],
                        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=config[i]["c"], alpha=0.8))

    plt.title(f"Analisis IH&S Kelompok 13 - {ticker_input} ({period_param})", fontsize=14, fontweight='bold')
    plt.xlabel("Tanggal")
    plt.ylabel("Harga")
    plt.grid(True, linestyle=':', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    running_model()

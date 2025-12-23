import numpy as np
from scipy.stats import skew
import matplotlib.pyplot as plt

# исправление инвертированного сигнала
def correct_inversion(signal):
    # центрируем сигнал и вычисляем ассиметрию
    signal_centered = signal - np.mean(signal)
    signal_skew = skew(signal_centered)

    # если асимметрия отрицательная, сигнал инвертирован
    if signal_skew < 0:
        corrected_signal = -signal_centered + np.mean(signal)
        return corrected_signal
    else:
        return signal

# Предобработка сигнала
def preprocess_signal(signal):
    # корректируем инверсию и центрируем сигнал (убираем постоянную составляющую)
    signal_corrected = correct_inversion(signal)
    signal_centered = signal_corrected - np.mean(signal_corrected)

    # визуализация сигнала
    plt.figure(figsize=(8, 6))
    plt.plot(signal_centered)
    plt.title("Обработанный сигнал")
    plt.xlabel("TS")
    plt.ylabel("Амплитуда")
    plt.show()

    return signal_centered
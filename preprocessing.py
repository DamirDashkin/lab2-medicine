import numpy as np
from scipy.stats import skew


def preprocess_signal(signal):
    """
    Предобработка сигнала:
    - коррекция инверсии по асимметрии
    - центрирование
    - нормализация амплитуды
    """
    if skew(signal) < 0:
        signal = -signal

    signal = signal - np.mean(signal)

    max_val = np.max(np.abs(signal))
    if max_val > 0:
        signal = signal / max_val

    return signal

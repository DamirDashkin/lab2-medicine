import os
import numpy as np
from struct import unpack
from scipy.stats import skew


def load_pulse_signal(filename):
    """
    Чтение пульсового сигнала из бинарного файла (2 байта на отсчёт)
    + базовая предобработка
    """
    try:
        with open(filename, 'rb') as f:
            file_size = os.path.getsize(filename)
            num_values = file_size // 2
            signal = np.array(unpack(f"{num_values}H", f.read()))

        return signal

    except Exception as e:
        print(f"Ошибка чтения файла {filename}: {e}")
        return None

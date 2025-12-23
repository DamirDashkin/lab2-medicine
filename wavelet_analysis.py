import numpy as np
import pywt


def dwt_frequency_bands(fs, levels):
    bands = []
    for lvl in range(1, levels + 1):
        f_low = fs / (2 ** (lvl + 1))
        f_high = fs / (2 ** lvl)
        bands.append((f_low, f_high))
    return bands


def compute_dwt_map(signal, wavelet, level=None):
    coeffs = pywt.wavedec(signal, wavelet, level=level)
    details = coeffs[1:]

    scalogram = []
    for d in details:
        resized = np.interp(
            np.linspace(0, len(d), len(signal)),
            np.arange(len(d)),
            np.abs(d)
        )
        scalogram.append(resized)

    return np.array(scalogram)

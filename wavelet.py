import numpy as np
import matplotlib.pyplot as plt
import pywt


def plot_wavelets(wavelet_names):
    # Вывод информации по вейвлетам
    print('discrete_wavelets-%s'%wavelet_names)
    for name in wavelet_names:
        wavelet = pywt.DiscreteContinuousWavelet(name)
        print(wavelet)
    # Графики вейвлет функций
    fig, axes = plt.subplots(2, 3, figsize=(12, 8))
    for col, name in enumerate(wavelet_names):
        wavelet = pywt.Wavelet(name)
        psi, phi, x = wavelet.wavefun(level=1)
        
        axes[0, col].plot(x, psi, 'b-', linewidth=2)
        axes[0, col].set_title(f'График самой вейвлет функции {name}')
        axes[0, col].grid(True, alpha=0.3)
        
        axes[1, col].plot(x, phi, 'r-', linewidth=2)
        axes[1, col].set_title(f'График масштабной функции {name}')
        axes[1, col].grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def dwt_frequency_ranges(fs, levels):
    # Соответствие уровня DWT частотным диапазонам
    ranges = []
    for j in range(1, levels + 1):
        f_low = fs / (2 ** (j + 1))
        f_high = fs / (2 ** j)
        ranges.append((f_low, f_high))
    return ranges

def dwt_scalogram(signal, wavelet, level=None):
    # Строим скалограмму
    coeffs = pywt.wavedec(signal, wavelet, level=level)
    details = coeffs[1:]  # D1 ... Dj

    scalogram = []
    for d in details:
        scalogram.append(np.abs(np.interp(
            np.linspace(0, len(d), len(signal)),
            np.arange(len(d)),
            d
        )))

    return np.array(scalogram)


def plot_dwt_scalogram(signal, wavelets):
    FS = 100
    plt.figure(figsize=(12, 9))

    # Строим график скалограммы
    for i, w in enumerate(wavelets, 1):
        S = dwt_scalogram(signal, w)
        levels = S.shape[0]

        # частотные диапазоны
        freq_ranges = dwt_frequency_ranges(FS, levels)

        plt.subplot(3, 1, i)
        plt.imshow(S, aspect='auto', cmap='jet', origin='lower')

        # подписи уровней с частотами
        yticks = np.arange(levels)
        ylabels = [
            f"D{j+1}: {freq_ranges[j][0]:.2f}–{freq_ranges[j][1]:.2f} Гц"
            for j in range(levels)
        ]
        plt.yticks(yticks, ylabels)

        # выделение уровня ЧСС
        for j, (f_low, f_high) in enumerate(freq_ranges):
            if 0.8 <= f_high and f_low <= 1.6:
                plt.axhline(j, color='white', linestyle='--', linewidth=1)

        plt.colorbar(label='|Коэффициент|')
        plt.title(f'DWT скалограмма ({w})')
        plt.xlabel('Ts')

    plt.tight_layout()
    plt.show()

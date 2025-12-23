import matplotlib.pyplot as plt
import numpy as np
import pywt

from wavelet_analysis import compute_dwt_map, dwt_frequency_bands


def show_wavelet_basis(wavelets):
    fig, ax = plt.subplots(2, len(wavelets), figsize=(12, 6))

    for i, wname in enumerate(wavelets):
        w = pywt.Wavelet(wname)
        psi, phi, x = w.wavefun(level=1)

        ax[0, i].plot(x, psi)
        ax[0, i].set_title(f"{wname} ψ")

        ax[1, i].plot(x, phi)
        ax[1, i].set_title(f"{wname} φ")

    plt.tight_layout()
    plt.show()


def show_signal_comparison(raw, processed, title=""):
    plt.figure(figsize=(12, 5))

    plt.subplot(2, 1, 1)
    plt.plot(raw)
    plt.title("Исходный сигнал")

    plt.subplot(2, 1, 2)
    plt.plot(processed)
    plt.title("После предобработки")

    plt.suptitle(title)
    plt.tight_layout()
    plt.show()


def visualize_scalogram(signal, wavelets, fs, save_path=None, show=True):
    plt.figure(figsize=(12, 8))

    for idx, w in enumerate(wavelets, 1):
        S = compute_dwt_map(signal, w)
        levels = S.shape[0]
        bands = dwt_frequency_bands(fs, levels)

        plt.subplot(len(wavelets), 1, idx)
        plt.imshow(S, aspect="auto", origin="lower", cmap="jet")

        labels = [
            f"D{i+1}: {b[0]:.2f}-{b[1]:.2f} Гц"
            for i, b in enumerate(bands)
        ]
        plt.yticks(np.arange(levels), labels)

        # диапазон ЧСС
        for i, (f1, f2) in enumerate(bands):
            if f1 <= 1.6 and f2 >= 0.8:
                plt.axhline(i, color="white", linestyle="--")

        plt.title(f"DWT ({w})")
        plt.colorbar()

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)

    if show:
        plt.show()
    else:
        plt.close()

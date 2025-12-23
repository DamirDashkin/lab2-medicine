import os

from io_utils import load_pulse_signal
from preprocessing import preprocess_signal
from visualization import (
    show_wavelet_basis,
    show_signal_comparison,
    visualize_scalogram
)

# =======================
# ПАРАМЕТРЫ
# =======================

DATA_DIR = "../АД Дудин"
RESULTS_DIR = "results"

FS = 100
WAVELETS = ["db4", "sym5", "coif1"]

PLOT_LIMIT = 3

# =======================


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)

    files = sorted([
        f for f in os.listdir(DATA_DIR)
        if (
            os.path.isfile(os.path.join(DATA_DIR, f))
            and f.startswith('d')
            and not f.lower().endswith('.tmp')
        )
    ])



    print(f"Найдено файлов: {len(files)}")

    show_wavelet_basis(WAVELETS)

    for idx, filename in enumerate(files):
        path = os.path.join(DATA_DIR, filename)
        print(f"[{idx + 1}] Обработка: {filename}")

        raw_signal = load_pulse_signal(path)
        if raw_signal is None:
            continue

        processed_signal = preprocess_signal(raw_signal)

        base = os.path.splitext(filename)[0]
        save_path = os.path.join(
            RESULTS_DIR,
            f"{base}_scalogram.png"
        )

        show_plots = idx < PLOT_LIMIT

        if show_plots:
            show_signal_comparison(
                raw_signal,
                processed_signal,
                title=f"Файл: {filename}"
            )

        visualize_scalogram(
            processed_signal,
            WAVELETS,
            FS,
            save_path=save_path,
            show=show_plots
        )

    print("Обработка завершена.")


if __name__ == "__main__":
    main()

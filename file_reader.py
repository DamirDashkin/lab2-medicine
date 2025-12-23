import os
import numpy as np
from struct import unpack
from scipy.stats import skew
import pandas as pd
import numpy as np

# ===========================
# === Предобработка сигнала ===
# ===========================
def preprocess_signal(signal):
    """
    Предобработка сигнала:
    - меняем знак, если асимметрия отрицательная
    - центрируем сигнал (вычитаем среднее)
    """
    s = skew(signal)
    if s < 0:
        signal = -signal
    signal = signal - np.mean(signal)
    signal = signal / np.max(np.abs(signal))
    return signal

# ===========================
# === Считывание пульсового сигнала ===
# ===========================
def read_pulse_signal(filename):
    """
    Чтение пульсового сигнала из двоичного файла (2-байтовое кодирование)
    """
    try:
        with open(filename, 'rb') as F:
            file_size = os.path.getsize(filename)
            num_values = file_size // 2
            signal = np.array(unpack(f'{num_values}H', F.read()))
        signal = preprocess_signal(signal)
        return signal
    except Exception as e:
        print(f"Ошибка чтения файла {filename}: {e}")
        return None

# ===========================
# === Загрузка данных из Excel ===
# ===========================
def load_medical_data(excel_file):
    """
    Загружает измеренные показатели (ЧСС, давление, температуру) из Excel
    """
    medical_data = {}
    if excel_file and os.path.exists(excel_file):
        df = pd.read_excel(excel_file)
        for _, row in df.iterrows():
            filename = str(row['Имя файла']).strip()
            medical_data[filename] = {
                'systolic_bp': row.get('Адс', None),
                'diastolic_bp': row.get('Адд', None),
                'pulse_rate_measured': row.get('Чсс', None),
                'temperature': row.get('Температура тела', None)
            }
    return medical_data

# ===========================
# === Загрузка всех данных ===
# ===========================
def read_all_data(data_folder = "../АД Дудин", excel_file="АД Дудин.xls"):
    """
    Загрузка бинарных сигналов и их медицинских данных
    """
    print(f"Поиск файлов с сигналами в папке: {data_folder}")
    if not os.path.exists(data_folder):
        print(f"Ошибка: папка '{data_folder}' не найдена!")
        return []

    # Считываем Excel
    medical_data = load_medical_data(os.path.join(data_folder, excel_file))

    # Считываем бинарные сигналы
    signal_files = [f for f in os.listdir(data_folder) if f.startswith('d')]
    signal_files.sort(key=lambda x: int(''.join(filter(str.isdigit, x)) or 0))

    signals_data = []
    for filename in signal_files:
        full_path = os.path.join(data_folder, filename)
        signal = read_pulse_signal(full_path)
        if signal is not None:
            signals_data.append({
                'filename': filename,
                'signal': signal,
                'pulse_rate_measured': medical_data.get(filename, {}).get('pulse_rate_measured', None),
                'systolic_bp': medical_data.get(filename, {}).get('systolic_bp', None),
                'diastolic_bp': medical_data.get(filename, {}).get('diastolic_bp', None),
                'temperature': medical_data.get(filename, {}).get('temperature', None)
            })
            print(f"Загружен {filename} ({len(signal)} отсчетов)")

    if not signals_data:
        print("Сигналы не найдены.")
    return signals_data

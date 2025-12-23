import os
from struct import unpack
import numpy as np
import matplotlib.pyplot as plt

def read_signal(filename):
    with open(filename, 'rb') as file:
        data = file.read()
        signal = np.array(unpack(f"{len(data)//2}H", data))

    maxv = max(signal)
    skip = False
    if maxv >= 1000:
        skip = True

    return signal, skip
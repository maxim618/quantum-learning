# 01_intro_to_qiskit_visual.py
# -----------------------------
# Визуализированный пример "Hello Quantum":
# - создаём квантовую схему (состояние Белла)
# - запускаем симуляцию
# - отображаем схему и распределение результатов

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# 1. Создаём квантовую схему
qc = QuantumCircuit(2, 2)
qc.h(0)              # суперпозиция
qc.cx(0, 1)          # запутывание
qc.measure([0, 1], [0, 1])  # измерение

# 2. Отображаем схему
print("Квантовая схема:")
print(qc.draw())     # текстовая версия
qc.draw('mpl')       # графическая версия

# 3. Настраиваем симулятор
backend = Aer.get_backend("aer_simulator")
transpiled = transpile(qc, backend)
result = backend.run(transpiled, shots=1024).result()

# 4. Результаты
counts = result.get_counts()
print("\nРезультаты измерений (распределение состояний):")
print(counts)

# 5. Отображаем гистограмму результатов
plot_histogram(counts)
plt.title("Распределение результатов измерений")
plt.show()

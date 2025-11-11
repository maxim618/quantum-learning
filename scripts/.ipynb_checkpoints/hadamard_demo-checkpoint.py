import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

# Проверка свойств матрицы Адамара
H = (1 / np.sqrt(2)) * np.array([[1, 1],
                                 [1, -1]])

print("Матрица Адамара H:\n", H)
print("\nH^2 =\n", H @ H)

# Визуализация на сфере Блоха
qc = QuantumCircuit(1)
qc.h(0)
state = Statevector.from_instruction(qc)

plot_bloch_multivector(state)
plt.show()

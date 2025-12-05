from qiskit import QuantumCircuit
import numpy as np
from qiskit.transpiler import PassManager
from rz_merger_pass import RZMergerPass

qc = QuantumCircuit(1, 1)
qc.h(0)
qc.rz(np.pi/4, 0)
qc.rz(np.pi/3, 0)
qc.x(0)
qc.measure(0, 0)

print("BEFORE optimization:")
print(qc.draw())
print(f"Depth: {qc.depth()}")
print(f"Size: {qc.size()}")
print(f"Gates: {qc.count_ops()}")

baseline_depth = qc.depth()
baseline_size = qc.size()

# Run your pass
pm = PassManager()
pm.append(RZMergerPass())
optimized_circuit = pm.run(qc)

print("\nAFTER optimization:")
print(optimized_circuit.draw())
print(f"Depth: {optimized_circuit.depth()}")
print(f"Size: {optimized_circuit.size()}")
print(f"Gates: {optimized_circuit.count_ops()}")

print(f"\nIMPROVEMENT:")
print(f"Depth: {baseline_depth} → {optimized_circuit.depth()} ({100*(baseline_depth-optimized_circuit.depth())/baseline_depth:.0f}% ↓)")
print(f"Size:  {baseline_size}  → {optimized_circuit.size()} ({100*(baseline_size-optimized_circuit.size())/baseline_size:.0f}% ↓)")

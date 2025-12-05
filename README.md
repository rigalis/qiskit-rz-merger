# qiskit-rz-merger

A small custom Qiskit transpiler pass that merges consecutive RZ rotations on the same qubit (RZ(θ₁); RZ(θ₂) → RZ(θ₁ + θ₂)).
This is a simple peephole optimization that reduces circuit depth and single-qubit gate count while preserving the circuit’s behavior.
The project helped me understand Qiskit’s transpiler pipeline, DAGCircuit representation, and how to write and test transformation passes.

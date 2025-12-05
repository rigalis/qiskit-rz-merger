from qiskit.transpiler.basepasses import TransformationPass
from qiskit.dagcircuit import DAGOpNode
from qiskit.circuit.library import RZGate

class RZMergerPass(TransformationPass):
    """Merge consecutive RZ(θ1); RZ(θ2) -> RZ(θ1+θ2) on same qubit."""
    
    def run(self, dag):
        merged_nodes = set()                                                                # for tracking merged nodes
                                                                                            
        for node in dag.topological_op_nodes():                                             #returns operation nodes in topological order
            if node.name == 'rz' and node not in merged_nodes:                              #only consider unmerged rz gates
                successors = list(dag.successors(node))                                     
                
                if len(successors) == 1:
                    succ = successors[0]
                    if (isinstance(succ, DAGOpNode)                                         #succ basically the immediate next gate (like peek iyk)
                        and succ.name == 'rz'                                               
                        and node.qargs == succ.qargs
                        and succ not in merged_nodes):

                        theta_sum = float(node.op.params[0]) + float(succ.op.params[0])     #just compute new rotation angle
                        new_rz = RZGate(theta_sum)                                          #building new rz gate

                        dag.substitute_node(node, new_rz)
                        dag.remove_op_node(succ)
                        merged_nodes.add(succ)
                        
        return dag

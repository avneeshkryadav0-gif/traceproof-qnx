from .findings import Finding

class DeadlockDetector:
    def __init__(self):
        # Maps sender_tid -> receiver_tid
        self.wait_for_graph = {}
        self.findings = []

    def analyze(self, events):
        # Build the graph
        for ev in events:
            # Class 0x10 is KERCALL_ENTER. Event ID 0x04 is MsgSend
            if ev.class_id == 0x10 and ev.event_id == 0x04:
                sender = ev.data1
                receiver = ev.data2
                if sender != 0 and receiver != 0:
                    self.wait_for_graph[sender] = receiver

        # Detect cycles using Depth-First Search (DFS)
        visited = set()
        path = []
        
        def dfs(node):
            if node in path:
                # We found a cycle!
                cycle_start = path.index(node)
                cycle = path[cycle_start:]
                cycle.append(node) # Close the loop for visual clarity
                
                cycle_str = " -> ".join(str(t) for t in cycle)
                self.findings.append(Finding(
                    severity="CRITICAL",
                    kind="DEADLOCK_CYCLE",
                    tid=node,
                    duration_ms=0.0,
                    message=f"IPC Deadlock detected! Cycle: {cycle_str}"
                ))
                return True
            
            if node in visited:
                return False
                
            visited.add(node)
            path.append(node)
            
            if node in self.wait_for_graph:
                if dfs(self.wait_for_graph[node]):
                    return True
                    
            path.pop()
            return False

        for thread in list(self.wait_for_graph.keys()):
            if thread not in visited:
                dfs(thread)

        return self.findings
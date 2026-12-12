from .findings import Finding

class LatencyAnalyzer:
    def __init__(self, threshold_ms=50.0):
        self.threshold = threshold_ms
        self.blocked_threads = {}
        self.findings = []

    def analyze(self, events):
        if not events:
            return []
            
        last_timestamp = events[-1].timestamp_ms

        for ev in events:
            if ev.class_id == 0x04:
                tid = ev.data2
                
                if ev.event_id in (0x04, 0x05, 0x07):
                    if tid not in self.blocked_threads:
                        self.blocked_threads[tid] = (ev.timestamp_ms, ev.event_id)
                        
                elif ev.event_id in (0x01, 0x02):
                    if tid in self.blocked_threads:
                        start_time, old_state = self.blocked_threads[tid]
                        duration = ev.timestamp_ms - start_time
                        
                        if duration > self.threshold:
                            state_names = {0x04: "SEND", 0x05: "RECEIVE", 0x07: "MUTEX"}
                            s_name = state_names.get(old_state, f"0x{old_state:02x}")
                            self.findings.append(Finding(
                                severity="HIGH",
                                kind="LATENCY",
                                tid=tid,
                                duration_ms=duration,
                                message=f"Thread blocked in {s_name} for {duration:.2f}ms"
                            ))
                        del self.blocked_threads[tid]

        for tid, (start_time, old_state) in self.blocked_threads.items():
            duration = last_timestamp - start_time
            if duration > self.threshold:
                state_names = {0x04: "SEND", 0x05: "RECEIVE", 0x07: "MUTEX"}
                s_name = state_names.get(old_state, f"0x{old_state:02x}")
                self.findings.append(Finding(
                    severity="CRITICAL",
                    kind="DEADLOCK",
                    tid=tid,
                    duration_ms=duration,
                    message=f"Thread stuck in {s_name} at end of trace for {duration:.2f}ms"
                ))
                
        return self.findings
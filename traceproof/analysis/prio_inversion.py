from .findings import Finding

class PriorityInversionDetector:
    def __init__(self):
        self.findings = []

    def analyze(self, events):
        # Tracks threads currently blocked on a mutex: tid -> mutex_id
        blocked_on_mutex = {}
        
        for ev in events:
            # Class 0x10 (KERCALL_ENTER), Event 0x0C (Mutex Lock)
            if ev.class_id == 0x10 and ev.event_id == 0x0C:
                tid = ev.data1
                mutex_id = ev.data2
                blocked_on_mutex[tid] = mutex_id
                
            # Class 0x10 (KERCALL_ENTER), Event 0x0D (Mutex Unlock)
            elif ev.class_id == 0x10 and ev.event_id == 0x0D:
                tid = ev.data1
                if tid in blocked_on_mutex:
                    del blocked_on_mutex[tid]
                    
            # Class 0x04 (THREAD_STATE), Event 0x01 (RUNNING)
            elif ev.class_id == 0x04 and ev.event_id == 0x01:
                running_tid = ev.data2
                # If someone is blocked on a mutex, and a DIFFERENT thread is running
                for blocked_tid, mutex in list(blocked_on_mutex.items()):
                    if blocked_tid != running_tid:
                        self.findings.append(Finding(
                            severity="HIGH",
                            kind="PRIORITY_INVERSION",
                            tid=blocked_tid,
                            duration_ms=0.0,
                            message=f"Thread {blocked_tid} blocked on Mutex {mutex}, but Thread {running_tid} is running!",
                            fix_suggestion=(
                                "Fix: Initialize the mutex with PTHREAD_PRIO_INHERIT.\n"
                                "  pthread_mutexattr_t attr;\n"
                                "  pthread_mutexattr_init(&attr);\n"
                                "  pthread_mutexattr_setprotocol(&attr, PTHREAD_PRIO_INHERIT);\n"
                                "  pthread_mutex_init(&mutex, &attr);"
                            )
                        ))
                        # Clear it so we don't spam the report
                        del blocked_on_mutex[blocked_tid] 
                        break
        return self.findings
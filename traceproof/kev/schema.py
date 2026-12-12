from dataclasses import dataclass

@dataclass
class TraceEvent:
    index: int
    class_id: int
    event_id: int
    timestamp_ms: float
    data1: int
    data2: int
    raw_type: int

    @property
    def class_name(self) -> str:
        classes = {
            0x00: "CONTROL", 
            0x01: "THREAD", 
            0x04: "THREAD_STATE", 
            0x10: "KERCALL_ENTER", 
            0x11: "KERCALL_EXIT",
            0x12: "KERCALL_INT"
        }
        return classes.get(self.class_id, f"CLASS_0x{self.class_id:02x}")
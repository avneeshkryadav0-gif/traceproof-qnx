import struct

def create_cycle_trace():
    header = (
        "TRACE_HEADER_BEGIN::TRACE_DATE::Thu Dec 10 05:51:28 2026"
        "TRACE_VER_MAJOR::2TRACE_VER_MINOR::01TRACE_LITTLE_ENDIAN::TRUE"
        "TRACE_ENCODING::16 byte eventsTRACE_CYCLES_PER_SEC::1000"
        "TRACE_CPU_NUM::1TRACE_HEADER_END::\n"
    )
    
    with open("fixtures/ipc_cycle.kev", "wb") as f:
        f.write(header.encode('ascii'))
        
        # Event: KERCALL_ENTER (0x10), MsgSend (0x04)
        # We use Time_Low as timestamp.
        # 1. Thread 100 sends to 200 at 10ms
        f.write(struct.pack("<HHIII", 0x1004, 100, 10, 0, 200))
        # 2. Thread 200 sends to 300 at 20ms
        f.write(struct.pack("<HHIII", 0x1004, 200, 20, 0, 300))
        # 3. Thread 300 sends to 100 at 30ms (Cycle complete!)
        f.write(struct.pack("<HHIII", 0x1004, 300, 30, 0, 100))
        
        # Advance time to end trace
        f.write(struct.pack("<HHIII", 0x0402, 0, 5000, 0, 9999))

    print("Generated fixtures/ipc_cycle.kev")

if __name__ == "__main__":
    create_cycle_trace()
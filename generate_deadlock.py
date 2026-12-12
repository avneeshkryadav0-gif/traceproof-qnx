import struct

def create_fake_trace():
    # 1. The Text Header
    header = (
        "TRACE_HEADER_BEGIN::TRACE_DATE::Thu Dec 10 05:51:28 2026"
        "TRACE_VER_MAJOR::2TRACE_VER_MINOR::01TRACE_LITTLE_ENDIAN::TRUE"
        "TRACE_ENCODING::16 byte eventsTRACE_CYCLES_PER_SEC::1000" # Using 1000 for easy math
        "TRACE_CPU_NUM::1TRACE_HEADER_END::\n"
    )
    
    with open("fixtures/ipc_deadlock.kev", "wb") as f:
        f.write(header.encode('ascii'))
        
        # Event Format: <HHIII (Type, Data1, Time_Low, Time_High, Data2)
        # Type: 0x0404 = Class 0x04 (THREAD_STATE), ID 0x04 (SEND)
        # Type: 0x0402 = Class 0x04 (THREAD_STATE), ID 0x02 (READY)
        
        # 1. Thread 2001 enters SEND at 10ms
        f.write(struct.pack("<HHIII", 0x0404, 0, 10, 0, 2001))
        
        # 2. Thread 2002 enters SEND at 20ms
        f.write(struct.pack("<HHIII", 0x0404, 0, 20, 0, 2002))
        
        # 3. Trace ends at 5000ms (Thread 2001 and 2002 are still stuck!)
        f.write(struct.pack("<HHIII", 0x0402, 0, 5000, 0, 9999)) # Random event to advance time

    print("Generated fixtures/ipc_deadlock.kev")

if __name__ == "__main__":
    create_fake_trace()
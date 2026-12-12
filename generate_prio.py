import struct

def create_prio_trace():
    header = ("TRACE_HEADER_BEGIN::TRACE_DATE::Thu Dec 10 05:51:28 2026"
              "TRACE_VER_MAJOR::2TRACE_VER_MINOR::01TRACE_LITTLE_ENDIAN::TRUE"
              "TRACE_ENCODING::16 byte eventsTRACE_CYCLES_PER_SEC::1000"
              "TRACE_CPU_NUM::1TRACE_HEADER_END::\n")
    with open("fixtures/prio_inversion.kev", "wb") as f:
        f.write(header.encode('ascii'))
        
        # Thread 500 (High Prio) tries to lock Mutex 99, but it's held by 100 (Low Prio)
        f.write(struct.pack("<HHIII", 0x100C, 500, 10, 0, 99))
        # Thread 200 (Medium Prio) wakes up and runs while 100 holds the lock
        f.write(struct.pack("<HHIII", 0x0401, 0, 20, 0, 200))
    print("Generated fixtures/prio_inversion.kev")

if __name__ == "__main__":
    create_prio_trace()
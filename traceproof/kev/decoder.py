import struct
import re
from .schema import TraceEvent

def decode_kev(file_path):
    with open(file_path, "rb") as f:
        data = f.read()

    header_end_marker = b"TRACE_HEADER_END::"
    header_end_idx = data.find(header_end_marker)
    
    if header_end_idx == -1:
        raise ValueError("Not a valid QNX KEV file (missing header)")

    # 1. Extract the header text
    header_text = data[:header_end_idx].decode('ascii', errors='ignore')
    
    # 2. Parse the clock speed dynamically (default to the real QNX speed if not found)
    cycles_per_sec = 2913002619
    match = re.search(r"TRACE_CYCLES_PER_SEC::(\d+)", header_text)
    if match:
        cycles_per_sec = int(match.group(1))
        
    print(f"Detected Clock Speed: {cycles_per_sec} cycles/sec")

    # 3. Start reading binary events
    binary_start = header_end_idx + len(header_end_marker)
    while data[binary_start] in (10, 13):
        binary_start += 1

    event_format = "<HHIII"
    event_size = struct.calcsize(event_format)
    
    offset = binary_start
    events = []
    index = 1
    
    while offset + event_size <= len(data):
        chunk = data[offset:offset+event_size]
        ev_type, ev_data1, time_low, time_high, ev_data2 = struct.unpack(event_format, chunk)
        
        # Skip padding
        if ev_type == 0 and ev_data1 == 0 and time_low == 0 and time_high == 0 and ev_data2 == 0:
            offset += event_size
            continue
            
        # Skip SYS_SYSPAGE
        if ev_type == 0x00f0:
            offset += event_size + ev_data1
            continue
            
        ev_class = (ev_type >> 8) & 0xFF
        ev_id = ev_type & 0xFF
        
        # Calculate timestamp using the dynamic clock speed!
        ms_timestamp = time_low / (cycles_per_sec / 1000.0)
        
        events.append(TraceEvent(
            index=index,
            class_id=ev_class,
            event_id=ev_id,
            timestamp_ms=ms_timestamp,
            data1=ev_data1,
            data2=ev_data2,
            raw_type=ev_type
        ))
        
        index += 1
        offset += event_size
        
    return events
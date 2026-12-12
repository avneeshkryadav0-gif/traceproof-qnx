# 1. The Anatomy of a QNX KEV File

Before we write Python, we need to understand what `tracelogger` writes to disk. 

A `.kev` file consists of two parts:
1. An ASCII Header
2. A Binary Event Payload

## The ASCII Header
Open any `.kev` file in a hex editor, and you will see text:
`TRACE_HEADER_BEGIN::TRACE_DATE::Thu Dec 10 2026...TRACE_CYCLES_PER_SEC::2913002619...`

This header tells us:
*   The CPU clock speed (critical for converting timestamps to milliseconds).
*   The endianness (Little Endian).
*   Where the header ends (`TRACE_HEADER_END::`).

## The Binary Payload
Immediately after `TRACE_HEADER_END::`, the binary events begin. Each event is exactly **16 bytes** in QNX 8.0, formatted as:

| Data Type | Name | Description |
| :--- | :--- | :--- |
| `uint16` | Type | The high byte is the Class, low byte is the Event ID. |
| `uint16` | Data 1 | Extra metadata (e.g., length of a payload). |
| `uint32` | Time_Low | The timestamp in CPU cycles. |
| `uint32` | Time_High | High bits of the timestamp. |
| `uint32` | Data 2 | The primary payload (often the Thread ID). |

*(Next, we will write the Python code to read this!)*
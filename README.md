# TraceProof QNX: Build Your Own Microkernel Trace Analyzer

Welcome! In this codelab, you will learn how to parse QNX 8.0 binary trace files (`.kev`) from scratch and build a Python tool that detects deadlocks and priority inversions in real-time systems.

**Time to complete:** ~30 minutes
**Difficulty:** Intermediate
**Prerequisites:** Python 3.9+, basic knowledge of C or OS concepts.

## Why build this?
QNX is a microkernel, meaning most of the OS runs in user space. When a deadlock occurs, traditional debuggers see nothing because the threads are simply blocked in `MsgSend()`. `tracelogger` provides the ground truth, but the binary `.kev` files are undocumented. This tool fills that gap.

## The Modules
1. [The Anatomy of a QNX KEV File](01-anatomy.md)
2. [Building the Binary Parser](02-parser.md)
3. [Detecting Deadlocks](03-deadlock.md)

*(Let's start by exploring the architecture of the KEV file!)*
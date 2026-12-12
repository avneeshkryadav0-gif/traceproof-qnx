import argparse
import os
import json
from .kev.decoder import decode_kev
from .analysis.latency import LatencyAnalyzer
from .analysis.deadlock import DeadlockDetector
from .analysis.prio_inversion import PriorityInversionDetector
from .report.html_report import generate_html_report

def main():
    parser = argparse.ArgumentParser(description="TraceProof QNX Analyzer")
    parser.add_argument("kev_file", help="Path to the .kev trace file")
    parser.add_argument("--html", help="Path to save the HTML report")
    parser.add_argument("--json", help="Path to save the JSON report")
    args = parser.parse_args()

    print(f"Analyzing: {os.path.basename(args.kev_file)}")
    events = decode_kev(args.kev_file)
    print(f"Decoded {len(events)} events.\n")

    # Run Analyzers
    latency_analyzer = LatencyAnalyzer(threshold_ms=50.0)
    latency_findings = latency_analyzer.analyze(events)
    
    deadlock_detector = DeadlockDetector()
    deadlock_findings = deadlock_detector.analyze(events)
    
    prio_detector = PriorityInversionDetector()
    prio_findings = prio_detector.analyze(events)

    all_findings = latency_findings + deadlock_findings + prio_findings

    # Print to Console
    if not all_findings:
        print("✅ No severe blocking events found. The system looks healthy.")
    else:
        print("🚨 FINDINGS:")
        print(f"{'Severity':<10} | {'Kind':<20} | {'Thread ID':<10} | {'Message'}")
        print("-" * 100)
        for f in all_findings:
            print(f"{f.severity:<10} | {f.kind:<20} | {f.tid:<10} | {f.message}")
            # Print the C-code fix suggestion if it exists
            if f.fix_suggestion:
                print(f"\n           -> {f.fix_suggestion}\n")
        print("-" * 100)

    # Generate HTML
    if args.html:
        generate_html_report(all_findings, args.html, os.path.basename(args.kev_file))
        
    # Generate JSON (For CI/CD Pipelines)
    if args.json:
        report_data = [{"severity": f.severity, "kind": f.kind, "tid": f.tid, "message": f.message} for f in all_findings]
        with open(args.json, "w") as file:
            json.dump(report_data, file, indent=4)
        print(f"✅ JSON Report generated at: {args.json}")

if __name__ == "__main__":
    main()
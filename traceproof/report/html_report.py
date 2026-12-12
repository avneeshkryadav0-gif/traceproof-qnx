import os
from datetime import datetime

def generate_html_report(findings, output_path, trace_filename):
    # Sort findings by severity and then duration
    findings = sorted(findings, key=lambda x: (x.severity == "CRITICAL", x.duration_ms), reverse=True)
    
    # Calculate summary stats
    critical_count = sum(1 for f in findings if f.severity == "CRITICAL")
    high_count = sum(1 for f in findings if f.severity == "HIGH")
    status_color = "#ff4d4d" if critical_count > 0 else "#4caf50"
    status_text = "CRITICAL ISSUES FOUND" if critical_count > 0 else "SYSTEM HEALTHY"

    # Build table rows
    rows = ""
    for f in findings:
        badge_color = "#ff4d4d" if f.severity == "CRITICAL" else "#ffa726"
        rows += f"""
        <tr>
            <td><span class="badge" style="background-color: {badge_color};">{f.severity}</span></td>
            <td>{f.kind}</td>
            <td><strong>{f.tid}</strong></td>
            <td>{f.duration_ms:.2f} ms</td>
            <td>{f.message}</td>
        </tr>
        """
    
    if not findings:
        rows = '<tr><td colspan="5" style="text-align: center; color: #4caf50;">No issues detected. Trace is clean.</td></tr>'

    # HTML Template
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>TraceProof QNX Report</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #121212;
                color: #e0e0e0;
                margin: 0;
                padding: 40px;
            }}
            .container {{
                max-width: 1000px;
                margin: 0 auto;
                background-color: #1e1e1e;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            }}
            h1 {{
                color: #bb86fc;
                border-bottom: 2px solid #333;
                padding-bottom: 10px;
            }}
            .header-info {{
                display: flex;
                justify-content: space-between;
                margin-bottom: 20px;
                font-size: 0.9em;
                color: #a0a0a0;
            }}
            .summary-cards {{
                display: flex;
                gap: 20px;
                margin-bottom: 30px;
            }}
            .card {{
                flex: 1;
                background-color: #2c2c2c;
                padding: 20px;
                border-radius: 8px;
                text-align: center;
            }}
            .card h2 {{
                margin: 0;
                font-size: 2em;
                color: #ffffff;
            }}
            .card p {{
                margin: 5px 0 0 0;
                color: #a0a0a0;
                text-transform: uppercase;
                font-size: 0.8em;
                letter-spacing: 1px;
            }}
            .status {{
                color: {status_color};
                font-weight: bold;
                font-size: 1.2em;
                text-align: center;
                margin-bottom: 20px;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
            }}
            th, td {{
                padding: 12px 15px;
                text-align: left;
                border-bottom: 1px solid #333;
            }}
            th {{
                background-color: #2c2c2c;
                color: #bb86fc;
            }}
            tr:hover {{
                background-color: #2a2a2a;
            }}
            .badge {{
                padding: 4px 8px;
                border-radius: 4px;
                color: white;
                font-weight: bold;
                font-size: 0.8em;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>TraceProof QNX Analysis</h1>
            <div class="header-info">
                <span>Trace File: <strong>{trace_filename}</strong></span>
                <span>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</span>
            </div>

            <div class="status">{status_text}</div>

            <div class="summary-cards">
                <div class="card">
                    <h2>{critical_count}</h2>
                    <p>Critical Findings</p>
                </div>
                <div class="card">
                    <h2>{high_count}</h2>
                    <p>High Severity Findings</p>
                </div>
                <div class="card">
                    <h2>{len(findings)}</h2>
                    <p>Total Findings</p>
                </div>
            </div>

            <h2>Detailed Findings</h2>
            <table>
                <thead>
                    <tr>
                        <th>Severity</th>
                        <th>Type</th>
                        <th>Thread ID</th>
                        <th>Duration</th>
                        <th>Description</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print(f"\n✅ HTML Report generated at: {output_path}")
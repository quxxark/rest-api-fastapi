#!/usr/bin/env python3
import subprocess
import os
import re
import sys
from datetime import datetime
from pathlib import Path


def get_next_report_number(reports_dir):
    if not os.path.exists(reports_dir):
        return 1
    
    max_number = 0
    for filename in os.listdir(reports_dir):
        if filename.endswith('.html'):
            match = re.match(r'^(\d{2})_', filename)
            if match:
                number = int(match.group(1))
                if number > max_number:
                    max_number = number
    
    return max_number + 1

def cleanup_old_reports(reports_dir, keep_count):
    if keep_count <= 0:
        for file in Path(reports_dir).glob("*.html"):
            file.unlink()
        return
    
    reports = sorted(
        Path(reports_dir).glob("*.html"),
        key=lambda x: x.stat().st_mtime
    )
    
    if len(reports) >= keep_count:
        for report in reports[:-(keep_count - 1) if keep_count > 1 else None]:
            report.unlink()

def main(keep_reports=3):
    reports_dir = "tests/reports"
    os.makedirs(reports_dir, exist_ok=True)
    
    cleanup_old_reports(reports_dir, keep_reports)

    report_number = get_next_report_number(reports_dir)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    

    new_name = f"{reports_dir}/{report_number:02d}_{timestamp}_test_report.html"
    
    cmd = [
        "pytest",
        "tests/",
        "-v",
        f"--html={reports_dir}/report.html",  # Временное имя
        "--self-contained-html"
    ]

    result = subprocess.run(cmd)
    
    temp_report = f"{reports_dir}/report.html"
    if os.path.exists(temp_report):
        os.rename(temp_report, new_name)
        print(f"[ INFO ] Report is generated: {new_name}")
    else:
        print("[ ERROR ] Report was not been generated")
    
    exit(result.returncode)

if __name__ == "__main__":
    keep_reports = 3
    
    if len(sys.argv) > 1:
        try:
            keep_reports = int(sys.argv[1])
            if keep_reports < 0:
                exit(1)
        except ValueError:
            exit(1)
    
    main(keep_reports)
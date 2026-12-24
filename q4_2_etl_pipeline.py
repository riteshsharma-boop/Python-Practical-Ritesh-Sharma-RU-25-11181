# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

SAMPLE_ROWS = [
    ["101", "Aarav", "CSE", "88", "Pass"],
    ["102", "Neha", "ECE", "76", "Pass"],
    ["103", "Rohan", "CSE", "92", "Pass"],
    ["104", "Priya", "IT", "64", "Pass"],
    ["105", "Karan", "ECE", "58", "Pass"],
    ["106", "Sneha", "CSE", "81", "Pass"],
    ["107", "Vikram", "IT", "45", "Fail"],
    ["108", "Ananya", "ECE", "90", "Pass"],
    ["109", "Deepak", "CSE", "72", "Pass"],
    ["110", "Meera", "IT", "85", "Pass"],
]

def main():
    # Step 1: Create students.csv
    with open("students.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(SAMPLE_ROWS)

    # Step 2: Read CSV and compute stats
    records = []
    branch_scores = defaultdict(list)
    with open("students.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["Score"] = int(row["Score"])
            records.append(row)
            branch_scores[row["Branch"]].append(row["Score"])

    threshold = 70
    filtered = [r for r in records if r["Score"] >= threshold]

    stats = {}
    for branch, scores in branch_scores.items():
        stats[branch] = {
            "count": len(scores),
            "min": min(scores),
            "max": max(scores),
            "mean": round(sum(scores) / len(scores), 2),
        }

    # Step 3: Export JSON
    output_json = {"summary_stats": stats, "filtered_records": filtered}
    with open("students_output.json", "w", encoding="utf-8") as f:
        json.dump(output_json, f, indent=4)

    # Step 4: Export XML
    root = ET.Element("Students")
    for r in filtered:
        student_el = ET.SubElement(root, "Student", id=r["ID"])
        ET.SubElement(student_el, "Name").text = r["Name"]
        ET.SubElement(student_el, "Branch").text = r["Branch"]
        ET.SubElement(student_el, "Score").text = str(r["Score"])
        ET.SubElement(student_el, "Status").text = r["Status"]
    tree = ET.ElementTree(root)
    tree.write("students_output.xml", encoding="utf-8", xml_declaration=True)

    # Step 5: Export styled HTML report
    rows_html = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Filtered Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 24px; }}
  table {{ border-collapse: collapse; width: 60%; }}
  th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
  th {{ background-color: #2c3e50; color: white; }}
</style>
</head>
<body>
  <h2>Students Scoring >= {threshold}</h2>
  <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    {rows_html}
  </table>
</body>
</html>"""
    with open("students_report.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("ETL completed: students.csv -> students_output.json, students_output.xml, students_report.html")

if __name__ == "__main__":
    main()

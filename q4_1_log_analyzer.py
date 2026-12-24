# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import datetime
from collections import Counter

SAMPLE_LOGS = [
    "2026-12-20 09:00:01 INFO Server started successfully",
    "2026-12-20 09:05:12 INFO User admin logged in",
    "2026-12-20 09:10:45 WARNING Disk usage reached 80 percent",
    "2026-12-20 09:15:20 ERROR Database connection timeout",
    "2026-12-20 09:16:00 INFO Retrying database connection",
    "2026-12-20 09:16:05 INFO Database connection established",
    "2026-12-20 09:20:30 WARNING High memory usage detected",
    "2026-12-20 09:25:11 INFO Scheduled backup started",
    "2026-12-20 09:28:40 INFO Scheduled backup completed",
    "2026-12-20 09:30:00 ERROR Failed to send email notification",
    "2026-12-20 09:35:22 INFO User guest viewed dashboard",
    "2026-12-20 09:40:18 WARNING API response slow",
    "2026-12-20 09:45:09 ERROR File upload failed",
    "2026-12-20 09:50:00 INFO Cache cleared successfully",
    "2026-12-20 09:55:14 INFO User admin updated settings",
    "2026-12-20 10:00:01 INFO Health check passed",
    "2026-12-20 10:05:33 WARNING CPU temperature elevated",
    "2026-12-20 10:10:12 ERROR Unauthorized access attempt",
    "2026-12-20 10:15:45 INFO User guest logged out",
    "2026-12-20 10:20:00 INFO Server shutdown initiated",
]

def main():
    # Step 1: Write sample server.log
    with open("server.log", "w", encoding="utf-8") as f:
        for line in SAMPLE_LOGS:
            f.write(line + "\n")

    # Step 2: Read and analyze server.log
    with open("server.log", "r", encoding="utf-8") as f:
        lines = f.readlines()

    total_lines = len(lines)
    total_words = 0
    total_chars = 0
    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    word_counter = Counter()

    for line in lines:
        total_chars += len(line)
        words = line.strip().split()
        total_words += len(words)
        for level in severity:
            if level in words:
                severity[level] += 1
        for w in words[3:]:  # Message words
            word_counter[w.lower()] += 1

    top_5 = word_counter.most_common(5)

    # Step 3: Write formatted report.txt
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("=== Server Log Analysis Report ===\n")
        f.write(f"Total Lines     : {total_lines}\n")
        f.write(f"Total Words     : {total_words}\n")
        f.write(f"Total Characters: {total_chars}\n\n")
        f.write("Severity Breakdown:\n")
        for level, count in severity.items():
            f.write(f"  {level:<8}: {count}\n")
        f.write("\nTop 5 Frequent Message Words:\n")
        for word, count in top_5:
            f.write(f"  {word:<15}: {count}\n")

    # Step 4: Append execution timestamp to audit.txt
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("audit.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] Log analysis completed. Lines parsed: {total_lines}\n")

    print("Generated server.log, report.txt, and updated audit.txt.")

if __name__ == "__main__":
    main()

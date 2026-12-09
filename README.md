# The-fake-server-log
Python Server Log Analyzer

A beginner-friendly defensive cybersecurity project built with Python to analyse server access logs, track failed login attempts and flag repeated authentication failures that may indicate suspicious activity.

About the Project

This project demonstrates how basic log analysis can support security monitoring.

The script reads a sample server access log, identifies failed login attempts, counts them by IP address and generates an alert when an IP reaches the configured threshold.

Features

- Reads server access logs from a text file.
- Identifies failed login attempts.
- Tracks failed attempts by IP address.
- Uses a configurable threshold (currently 3 attempts).
- Flags IP addresses with repeated failed login attempts.
- Handles missing log files with an error message.

Technologies Used

- Python 3
- Collections module ("defaultdict")
- File handling
- String parsing
- Conditional statements

No external Python libraries are required.

Project Structure

The-fake-server-log/
│
├── README.md
├── log_analyzer.py
└── server_access.log

How It Works

1. The script opens the server access log file.
2. It searches for entries marked "Status: FAILED".
3. It extracts the IP address from each matching entry.
4. It counts failed attempts for each IP address.
5. It compares the counts against the configured threshold.
6. It displays an alert for IP addresses reaching the threshold.

How to Run

Prerequisites: Python 3 installed on your system.

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

python log_analyzer.py

Make sure "server_access.log" is in the same folder as the Python script.

Sample Result

The included sample log contains four failed login attempts from the same IP address.

Expected alert:

[*] Starting Blue Team Log Analysis...

[🚨 ALERT] Possible Brute Force Attack Detected!
 -> Malicious IP: 203.0.113.5
 -> Total Failed Attempts: 4
 -> Recommended Action: Block IP at firewall level immediately.

The script generates an alert and recommendation only. It does not automatically block IP addresses or modify firewall settings.

Current Limitations

- Detection is based on a fixed threshold.
- Failed attempts are counted across the entire log file, not within a time window.
- Log parsing uses a simple text-matching approach.
- The script does not validate IP addresses.
- The sample log is simulated data, not collected from a live server.

What I Learned

Through this project, I practised:

- Python dictionaries and "defaultdict".
- Reading and processing text files.
- Extracting information from log entries.
- Tracking repeated events.
- Understanding basic security monitoring concepts.
- Identifying patterns that may indicate suspicious authentication activity.

Future Improvements

- Add time-based failed login detection.
- Improve log parsing and input validation.
- Generate a structured alert report.
- Add automated test cases.
- Improve detection accuracy.

Disclaimer

This project is created for educational purposes using simulated log data. It demonstrates basic defensive log analysis and is not a production-ready security monitoring system.

Author

Unnati Joshi

GitHub: https://github.com/junnati99-gif

LinkedIn: https://linkedin.com/in/unnati-joshi-736b18375
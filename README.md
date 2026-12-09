# The-fake-server-log
Python-Based Server Log Analyzer | Cybersecurity Project

- Developed a Python-based defensive log monitoring script to analyse server access logs and identify repeated failed login attempts.
- Used Python's "defaultdict" to track failed authentication attempts by IP address.
- Implemented a configurable-style threshold check (currently set to 3 attempts) to flag potential brute-force activity.
- Generated alerts with IP addresses, failed attempt counts and recommended security review actions.
- Used Python's built-in libraries without external dependencies.
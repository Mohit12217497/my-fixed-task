Read `/app/access.log` and write a JSON report to `/app/report.json`.

1. `total_requests` must equal the number of non-empty lines in `/app/access.log`.
2. `unique_ips` must equal the number of distinct client IP addresses, using the first token on each non-empty line.
3. `top_path` must equal the most frequently requested path extracted from the quoted request line in `/app/access.log`.

The file `/app/report.json` must be valid JSON and contain only those three fields.
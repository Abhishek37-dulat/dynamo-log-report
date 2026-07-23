A plain-text web-server access log in the common Apache/Nginx format is at /app/access.log. Each line starts with the client IP address, followed by the usual identity fields and timestamp, then a quoted request line such as "GET /index.html HTTP/1.1", then the response status code and byte size.

Parse the log and write a summary as a single JSON object to /app/report.json with exactly these three keys:

- total_requests: the total number of request lines in the log, as an integer.
- unique_ips: the number of distinct client IP addresses, taken from the first whitespace-separated field of each line, as an integer.
- top_path: the request path that is requested most often — the path token that follows the HTTP method inside the quoted request line, e.g. "/index.html" — as a string.

Success criteria:

1. /app/report.json exists and holds a single JSON object whose keys are exactly total_requests, unique_ips, and top_path.
2. total_requests equals the total number of request lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the request path that appears in the most log lines.

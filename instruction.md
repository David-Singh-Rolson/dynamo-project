There is an Apache-style access log located at `/app/access.log`. Analyze the traffic and produce a summary report saved to `/app/report.json`.

The summary report must be a JSON file containing the following keys:
1. `total_requests`: The total number of requests in the log file (integer).
2. `unique_ips`: The number of unique client IP addresses (integer).
3. `top_path`: The most frequently requested URL path (string).

Success Criteria:
1. Write the summary report to `/app/report.json`.
2. The key `total_requests` must contain the exact total count of requests.
3. The key `unique_ips` must contain the exact count of unique client IP addresses.
4. The key `top_path` must contain the path of the most popular request.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.

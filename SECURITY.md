# Security Policy

This branch currently contains a static GitHub Pages site. It does not authenticate users, process payments, or transmit service requests. Browser localStorage is not a secure database and must not contain secrets or sensitive personal data.

Before adding backend functionality:
- Keep API keys and service-role secrets out of client-side code and Git.
- Use server-side functions for privileged operations.
- Enforce row-level security and least-privilege authorization.
- Validate and rate-limit public inputs server-side.
- Add dependency and secret scanning to CI.
- Review HTTPS, domain and DNS ownership.

Report vulnerabilities privately to the repository owner; do not publish credentials or customer data in public issues.

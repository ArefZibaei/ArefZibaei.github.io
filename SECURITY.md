# Security Policy

## Current release status
The AgriNexa branch is a static prototype. Farm records, operation logs, automation rules and lab report metadata are stored in browser localStorage only. They are not a secure database, are not synchronized and must not contain passwords, API keys, health records, financial secrets or other sensitive information. No physical equipment is controlled by this version.

## Reporting
Do not publish credentials, private farm data or exploitable vulnerabilities in public issues. Contact the repository owner privately through GitHub's private vulnerability reporting feature if enabled.

## Requirements before production
- Keep all secrets and privileged tokens server-side; never expose service-role keys in frontend code.
- Use authenticated sessions, MFA for privileged users, least privilege and server-side authorization.
- Enforce tenant isolation and database row-level security; add negative authorization tests.
- Validate and rate-limit every public API and upload; scan files and store private objects behind expiring links.
- Protect against XSS, CSRF, injection, SSRF and insecure direct object references.
- Encrypt traffic and backups; define retention, deletion and restore tests.
- Maintain audit logs for access to sensitive farm, lab, customer and transaction records.
- Separate IoT device credentials from user credentials; require manual override, emergency stop, fail-safe defaults and staged simulation before actuation.
- Add dependency, secret and container scanning plus independent security review before launch.

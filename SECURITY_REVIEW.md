# Application Security Review

**Project:** Climate Emissions Explorer  
**Author:** Emmanuel Effa  
**Assessment date:** 18 December 2026  
**Assessment type:** Internal application security review

## 1. Executive Summary

I conducted a security review of Climate Emissions Explorer,
a Python Flask web application backed by SQLite.

The assessment focused on input validation, secure configuration,
HTTP security headers, HTML output escaping and third-party
dependency management.

I implemented security improvements and expanded the automated
test suite from 6 to 14 tests.

A dependency audit initially identified five reported findings
across two packages, representing three distinct security
advisories. Following dependency upgrades, a subsequent audit
reported no known vulnerabilities in the tested environment.

All 14 automated tests passed following remediation.

The assessment was conducted in a local development environment.
Its findings are limited to the controls and dependencies reviewed.

## 2. Scope and Methodology

### 2.1 Assessment Scope

The assessment covered the following areas:

- Flask application configuration
- User input validation
- HTML output escaping
- HTTP response security headers
- Third-party Python dependencies
- Error handling
- Automated regression testing

### 2.2 Tools and Technologies

| Tool | Purpose |
|------|---------|
| Python | Application development |
| Flask | Web application framework |
| SQLAlchemy | Database interaction |
| pytest | Automated security and regression testing |
| pip-audit | Dependency vulnerability auditing |
| Browser Developer Tools | HTTP response header verification |
| Git and GitHub | Version control and change tracking |

### 2.3 Assessment Methodology

I followed a structured assessment process:

1. Established a baseline using existing automated tests.
2. Reviewed application code and configuration.
3. Identified missing or insufficient security controls.
4. Created automated tests to verify expected behaviour.
5. Implemented remediation measures.
6. Re-ran automated tests to identify regressions.
7. Verified HTTP security headers through browser developer tools.
8. Audited and updated vulnerable dependencies.
9. Conducted a final dependency audit and regression test.

### 2.4 Assessment Limitations

The review was conducted in a local development environment.
Production infrastructure, network-level security and active
penetration testing were outside the assessment scope.

## 3. Security Findings and Risk Assessment

### F-01 — Missing Search Input Length Restriction

| Attribute | Details |
|---|---|
| Severity | Informational |
| Category | Input Validation |
| Affected endpoint | /countries |
| Status | Remediated |

#### Observation

The search endpoint accepted input exceeding 100 characters
without enforcing an application-level length restriction.

#### Potential Impact

Excessively long search queries could result in unnecessary
resource consumption. No measurable service disruption or
unauthorised data access was demonstrated.

#### Remediation

Implemented a maximum input length of 100 characters through
both frontend and backend validation.

#### Verification

- 100-character input returned HTTP 200.
- 101-character input returned HTTP 400.
- Automated boundary tests passed.

### F-02 — Debug Mode Enabled by Default

| Attribute | Details |
|---|---|
| Severity | Low |
| Category | Security Misconfiguration |
| Affected component | Flask application startup |
| Status | Remediated |

#### Observation

Debug mode was explicitly enabled when launching the
application directly using Python.

#### Potential Impact

Public exposure could disclose internal application
details, stack traces and debugging capabilities.

The assessed environment was restricted to localhost,
reducing the likelihood of external exploitation.

#### Remediation

Implemented environment-based configuration with
debugging disabled by default.

#### Verification

- Debug mode disabled without an environment variable.
- Debug mode enabled when FLASK_DEBUG=1.
- All existing regression tests passed.

### F-03 — Missing HTTP Security Headers

| Attribute | Details |
|---|---|
| Severity | Low |
| Category | Security Misconfiguration |
| Affected component | HTTP responses |
| Status | Remediated |

#### Observation

The application did not initially provide three additional
browser security headers.

#### Potential Impact

Missing browser security controls reduced protection against
clickjacking, MIME sniffing and unauthorised content loading.

#### Remediation

Implemented the following response headers:

- X-Frame-Options: DENY
- X-Content-Type-Options: nosniff
- Content-Security-Policy: default-src 'self';
  object-src 'none'; frame-ancestors 'none'

#### Verification

- Added three automated header tests.
- Verified response headers using browser developer tools.
- All 14 regression tests passed.

### F-04 — Vulnerable Python Dependencies

| Attribute | Details |
|---|---|
| Severity | Low |
| Category | Vulnerable Components |
| Affected packages | pip and Werkzeug |
| Status | Remediated locally |

#### Observation

A dependency audit identified five reported findings
representing three distinct security advisories.

| Package | Previous version | Updated version |
|---|---|---|
| pip | 26.1 | 26.3.1 |
| Werkzeug | 3.1.8 | 3.1.9 |

#### Advisory References

- PYSEC-2026-196
- PYSEC-2026-3721
- PYSEC-2026-4312

#### Risk Assessment

The Werkzeug issue affected Windows NTFS environments,
while the assessed application ran on macOS. The pip
issues affected package installation operations.

#### Remediation

Upgraded both affected packages and established a minimum
Werkzeug dependency version in requirements.txt.

#### Verification

- Re-audited the environment using pip-audit.
- No known vulnerabilities were reported.
- All 14 automated tests passed after remediation.

### F-05 — HTML Output Escaping

| Attribute | Details |
|---|---|
| Classification | Existing security control |
| Category | Cross-Site Scripting (XSS) Prevention |
| Affected endpoint | /countries |
| Status | Verified |

#### Observation

The application displays user-supplied search terms
through Flask's Jinja templating engine.

#### Assessment

I verified that HTML markup supplied through the search
parameter was escaped before being returned in the
HTML response.

#### Verification

- Submitted the test input `<b>Hello</b>`.
- Confirmed an HTTP 200 response.
- Verified that escaped HTML was present.
- Confirmed that the original markup was absent.

#### Outcome

The existing HTML escaping control behaved as expected
for the tested input. A regression test was added to
detect future changes to this behaviour.

No additional remediation was required for this test case.

## 4. Supporting evidence

Local review on 18 December 2026 · macOS · Python 3.13.5

| Check | Observed result |
|---|---|
| 01 · Baseline tests | All six original tests passed. SQLAlchemy reported legacy API warnings. |
| 02 · Input validation before | A 101-character search returned HTTP 200 where the new test expected 400. Eight other tests passed. |
| 03 · Missing security headers | The homepage returned HTTP 200 without X-Frame-Options. The new test expected DENY. Eleven other tests passed. |
| 04 · Security headers verified | Browser developer tools showed X-Frame-Options, X-Content-Type-Options and Content-Security-Policy on the local homepage. |
| 05 · Dependency audit before | The audit returned five rows for pip and Werkzeug. Two advisory IDs appeared twice, leaving three distinct advisories. |
| 06 · Dependency audit after | After upgrading pip and Werkzeug, pip-audit reported no known vulnerabilities in the local environment. |
| 07 · Regression tests | All 14 tests passed in 0.54 seconds after the upgrades. |

### Before and after the header change

![The homepage response lacked X-Frame-Options](docs/evidence/03-missing-security-headers.webp)

![The browser received all three headers on the homepage](docs/evidence/04-security-headers-verified.webp)

### Search validation

![The initial test received 200 for a 101-character search](docs/evidence/02-input-validation-before.webp)

After the change, the [boundary tests](tests/test_app.py) confirmed HTTP 200 for 100 characters and HTTP 400 for 101.

## 5. Conclusion and Recommendations

The security review resulted in improvements to input
validation, application configuration, HTTP response
security headers and dependency management.

The automated test suite increased from 6 to 14 tests,
with all tests passing following remediation.

The final dependency audit reported no known vulnerabilities
in the assessed environment.

### Recommendations

- Schedule regular dependency vulnerability audits.
- Integrate automated tests into a CI/CD pipeline.
- Review security headers when introducing external resources.
- Conduct a separate production security assessment before
  deployment.
- Maintain security documentation as the application evolves.

### Limitations

This assessment represents a point-in-time review of the
application within a local development environment.

It does not guarantee the absence of security vulnerabilities
or constitute a comprehensive penetration test.
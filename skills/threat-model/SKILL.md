---
name: threat-model
description: Map assets, actors, trust boundaries, threats, and required controls before implementing or approving security-sensitive changes.
---

# Threat model

## When to use

Use before implementing or approving changes that touch authentication, authorization, secrets, credentials, payments, tenant isolation, file uploads, webhooks, administrative actions, dynamic code or shell execution, or dependency and build-chain boundaries.

## Procedure

1. Define the scope in concrete terms: assets to protect, actors (anonymous, authenticated, privileged, internal, or compromised dependency), trust boundaries, entry points, and existing controls.
2. Check the entry points and data flows against core threat classes: spoofing, tampering, repudiation (missing audit trail), information disclosure, denial of service, elevation of privilege, and supply-chain exposure.
3. Separate confirmed vulnerabilities or missing controls in the current code and design from unconfirmed risks that depend on runtime deployment or external configuration.
4. Assign every material threat one explicit outcome: a preventive control in code, a detective control with alerting, a compensating manual control with an owner, or an explicitly accepted risk with rationale.
5. Name the concrete tests, negative cases, or probes that prove each required control works as intended.

## Boundaries

- Do not accept "warn and continue" or silent fallback for authentication, authorization, tenant isolation, secret handling, injection, or payment-critical failures.
- This is a design and analysis pass by default; do not modify production configuration, run active exploits against live systems, or introduce new security dependencies without authorization.
- Keep real secrets, tokens, and private customer data out of examples, logs, and reports.
- Do not claim a system is secure overall; state the exact boundary you analyzed and what remains out of scope.

## Result

Return a concise threat model listing scope, assets, trust boundaries, entry points, prioritized threats (confirmed and unconfirmed), required controls, verification probes, and residual risks.

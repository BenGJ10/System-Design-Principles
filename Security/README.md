# Chapter 11: Security

How to protect a system and its users: the core principles, proving who users and services are, deciding what they may do, tokens, OAuth and single sign-on, encryption and key management, secrets and passwords, securing APIs, the most common web attacks, network protection, and the compliance rules that apply to personal data and payments.

**Total time:** ~9.5 hours. **Prerequisites:** [Foundations](../Introduction/README.md), [Networking](../Networking/README.md) (especially HTTP and HTTPS); [Architecture Patterns](../Architecture%20Patterns/README.md) and [Observability](../Observability/README.md) are helpful for later lessons.

**New to this?** Every lesson opens with a **"Start here: the basics"** section: the idea in plain English, an everyday analogy (securing a house, an office badge, a festival wristband, a hotel key card, keys in a hospital, a locked box, a key cabinet, a bank counter, a building with zones, a pharmacy's register), a diagram and the new words explained. Read that first, then the deeper sections.

![Defence in depth: many layers, each assuming the others can fail](diagrams/defense-in-depth.svg)

---

## Lessons

| # | Lesson | You'll be able to… | Time |
|:-:|---|---|:-:|
| 1 | [Security Fundamentals](1.%20Security%20Fundamentals.md) | Use the CIA triad and STRIDE to threat-model a feature; apply defence in depth, least privilege and zero trust | 45 min |
| 2 | [Authentication and Authorization](2.%20Authentication%20and%20Authorization.md) | Separate AuthN from AuthZ; compare sessions and tokens; use MFA and passkeys; check access on every request | 50 min |
| 3 | [JSON Web Tokens](3.%20JSON%20Web%20Tokens.md) | Read and validate a JWT; choose HS256 or RS256; use short-lived access tokens with rotating refresh tokens | 45 min |
| 4 | [OAuth 2.0 and OpenID Connect](4.%20OAuth%202.0%20and%20OpenID%20Connect.md) | Walk through authorization code + PKCE and client credentials; explain OIDC, SSO and SAML | 55 min |
| 5 | [Access Control](5.%20Access%20Control.md) | Choose RBAC, ABAC or ReBAC; separate policy decision from enforcement; apply least-privilege IAM | 50 min |
| 6 | [Encryption](6.%20Encryption.md) | Encrypt in transit and at rest; explain envelope encryption with a KMS; manage and rotate keys | 50 min |
| 7 | [Secrets and Passwords](7.%20Secrets%20and%20Passwords.md) | Keep secrets in a manager with short-lived credentials; store passwords with Argon2id or bcrypt | 45 min |
| 8 | [API Security](8.%20API%20Security.md) | Apply the OWASP API Top 10; use API keys and HMAC signing well; validate input; configure CORS | 50 min |
| 9 | [OWASP Top 10](9.%20OWASP%20Top%2010.md) | Explain and prevent injection, XSS, CSRF, SSRF and broken access control; know the 2025 list | 55 min |
| 10 | [Network Security](10.%20Network%20Security.md) | Lay out a VPC with public, private and isolated tiers; use security groups, WAF and DDoS protection | 50 min |
| 11 | [Compliance and Audit](11.%20Compliance%20and%20Audit.md) | Design for GDPR, DPDP, PCI DSS and SOC 2; shrink scope with tokenisation; keep trustworthy audit logs | 50 min |

---

## Chapter checklist

- [ ] I can threat-model a feature with STRIDE and name a mitigation for each threat
- [ ] I can explain the difference between authentication and authorization, and where each happens
- [ ] I can choose between session cookies and JWTs and set cookie flags correctly
- [ ] I can list the checks an API must make when validating a JWT
- [ ] I can draw the OAuth authorization code flow with PKCE and say why PKCE exists
- [ ] I can explain when RBAC isn't enough and what ABAC or ReBAC adds
- [ ] I can explain envelope encryption and why disk encryption doesn't stop SQL injection
- [ ] I can say why passwords are hashed with Argon2id or bcrypt and never encrypted
- [ ] I can verify a signed webhook and protect it against replays
- [ ] I can explain and prevent SQL injection, XSS, CSRF and SSRF
- [ ] I can draw a secure VPC layout and explain how security groups reference each other
- [ ] I can design deletion, residency and audit logging for personal data

---

## Diagrams

| Diagram | Used in |
|---|---|
| [Defence in depth](diagrams/defense-in-depth.svg) | Security Fundamentals |
| [Sessions vs tokens](diagrams/session-vs-token.svg) | Authentication and Authorization |
| [Inside a JWT](diagrams/jwt-structure.svg) | JSON Web Tokens |
| [OAuth roles](diagrams/oauth-roles.svg) | OAuth 2.0 and OpenID Connect |
| [RBAC vs ABAC](diagrams/rbac-abac.svg) | Access Control |
| [Envelope encryption](diagrams/envelope-encryption.svg) | Encryption |
| [Password hashing](diagrams/password-hashing.svg) | Secrets and Passwords |
| [HMAC request signing](diagrams/hmac-signing.svg) | API Security |
| [CSRF](diagrams/csrf-attack.svg) · [SSRF](diagrams/ssrf-attack.svg) | OWASP Top 10 |
| [Secure VPC layout](diagrams/vpc-security.svg) | Network Security |
| [PCI tokenisation](diagrams/pci-tokenization.svg) | Compliance and Audit |

Diagrams are in [`diagrams/`](diagrams/) (`.svg` + editable `.drawio`), generated from [`tools/diagrams/security.py`](../tools/diagrams/security.py). The OAuth flow in lesson 4 is a Mermaid sequence diagram.

[← Chapter 10: Observability](../Observability/README.md) · [Back to the main guide](../README.md) · [Chapter 12: Case Studies →](../High%20Level%20Designs/README.md)

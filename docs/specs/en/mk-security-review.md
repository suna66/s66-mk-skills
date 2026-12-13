# mk-security-review Draft Specification

## Problem Statement
- The section's primary development targets are systems on public clouds such as AWS, web apps, and smartphone apps, requiring security reviews that span both application code and cloud configurations.
- Known dependency vulnerabilities and repository management issues alone overlook issues in authentication/authorization, trust boundaries, API design, permissions across AWS resources, and data flows.
- Objective: Review specifications, designs, implementations, IaC, and, when necessary, live environments in phases according to risk, leading to remediation and re-verification.
- Success State: Make critical threats, evidence, impact, countermeasures, verification conditions, and unverified items traceable, usable both at the design stage and before release.

## Scope & Assumptions
- Primary Targets: Cloud IaC (AWS CDK/CloudFormation, Terraform/OpenTofu, Azure Bicep/ARM, Google Cloud Infrastructure Manager / Deployment Manager), web frontends, web APIs/backends, smartphone apps, authentication infrastructure, and data storage/communication/operations design.
- Supported Technologies: Prioritize TypeScript/JavaScript, Python, Go, and Rust. Handle React, etc. for web, and iOS/Android/cross-platform for mobile according to the actual project structure.
- Cloud: Perform static reviews according to the actual IaC frameworks and clouds (AWS/Azure/GCP, etc., including mixed setups) detected in the project.
- Inputs: Current folder, target paths, `docs/spec/*.md`, `AGENTS.md`, architecture diagrams, various IaC definitions/synthesized templates, API definitions, code, CI, and user-provided background, data classification, and internal policies.
- Out of Scope: In principle, do not duplicate dependency library vulnerability/OSS license audits (mk-dependency-audit) or current Git file secret scanning and `.gitignore` audits (mk-project-audit). However, reference and coordinate on related risks discovered.
- Default: Local static `audit`. `cloud` mode is not supported; no live cloud API connections, modifications, deployments, or offensive testing are performed.

## Use Cases & Workflows
### UC-001 Specification & Design Review (design)
1. Read specifications and design documents to organize protected assets, users, permissions, data flows, trust boundaries, and external integrations.
2. Identify threats and abuse scenarios referencing STRIDE, etc., and point out gaps in authentication, authorization, data protection, logging, and recovery requirements.
3. Create proposed additional requirements, confirmation questions, and security test perspectives linked to `FR-xxx`. Do not finalize or rewrite existing specifications without user approval.

### UC-002 Application & IaC Review (audit, default)
1. Detect technologies, execution environments, CDK/CloudFormation, and Web/API/mobile code under the current directory.
2. Inspect source code within a safe scope, and if necessary, confirm with the user before running `CDK synth` and static analysis.
3. Cross-check CDK source against synthesized CloudFormation, and review the division of responsibility between cloud configuration and application code.
4. Record findings while separating Confirmed, Suspected, and Unverified.

### UC-003 AWS Live Environment Review (cloud, future extension, out of scope for initial version)
1. Confirm AWS account, region, target environment, read-only permissions, data to retrieve, and approval for API communication.
2. Within the permitted scope, inspect actual configurations of AWS Config, Security Hub, IAM, S3, networking, logs, etc.
3. Check diffs between CDK definitions and the live environment, manual changes, and monitoring settings. Mark unobtainable information as unverified.
4. Do not modify resources, change configurations, or deploy.

### UC-004 Remediation Planning & Fix (plan/fix)
1. For each finding, organize impact scope, candidate countermeasures, trade-offs, related requirements, and regression tests.
2. Only upon explicit request, `fix` checks existing working tree changes and performs approved low-risk code/IaC modifications.
3. IAM permission changes, public access setting changes, encryption keys/Secrets, data deletion, production changes, and AWS resource operations require individual approval.
4. Verify and report Fixed, Residual, New, and Unverified items.

### UC-005 Re-verification (verify)
- Maintain past SEC IDs and compare diffs under equivalent inspection conditions. If verification is not possible, do not conclude that it has become safe.

## Requirements
### Functional Requirements
- FR-001 [Proposed] Provide 6 modes: `design`/`audit`/`cloud`/`plan`/`fix`/`verify`.
- FR-002 [Proposed] Detect languages, Web/API/mobile, IaC, CI, and specifications from the current folder, and explicitly state the target scope.
- FR-003 [Proposed] Extract data flows, protected assets, principals, trust boundaries, and attack surfaces, and create a threat model based on STRIDE, etc.
- FR-004 [Proposed] Inspect authentication, authorization (including object-level / tenant isolation), sessions, tokens, privilege escalation, and administrative operations.
- FR-005 [Proposed] Check applicability of SQL/command/template injection, XSS, CSRF, SSRF, path traversal, file upload, deserialization, and resource exhaustion.
- FR-006 [Proposed] Review API authentication, authorization, input limits, CORS, rate limiting, error information, replay protection, and external integrations.
- FR-007 [Proposed] Review data classification, protection at rest/in transit, key management, retention/deletion, sensitive information output in logs, backups, and user isolation.
- FR-008 [Finalized] Evaluate configurations such as IAM/RBAC, trust relationships, public exposure settings, networking, encryption/key management, Secrets/State, audit logs, backups, and workload identities from detected IaC (AWS CDK/CloudFormation, Terraform/OpenTofu, Azure Bicep/ARM, Google Cloud IaC) sources and existing synthesized templates.
- FR-009 [Proposed] Select available local tools such as cdk-nag, CloudFormation Guard, Checkov, Trivy config, tfsec, Terraform validate, and Bicep linter, and record rules, versions, targets, and suppression reasons. Do not install uninstalled tools without authorization.
- FR-010 [Proposed] Before running `CDK synth`, check for potential code execution, external communication, and side effects, and obtain necessary approval. Do not execute `cdk deploy` as part of the audit.
- FR-011 [Proposed] Cross-cut CDK definitions and Web/API implementations to evaluate authentication, authorization, network, and logging responsibilities from entry point to data storage.
- FR-012 [Finalized] Do not connect to live AWS environments in the initial version. Treat future `cloud` mode as an extension requirement premised on individual approval of targets, permissions, and external communication, with IaC-vs-live diff investigation out of scope for the initial version.
- FR-013 [Finalized] Detect iOS/Android native and React Native/Flutter from the project, and review smartphone app local storage, Keychain/Keystore, auth tokens, communication, WebView, Deep Links, permissions, logs, backups, certificate validation, and API integration.
- FR-014 [Finalized] Use static analysis and safe test cases, distinguishing executed checks, unexecuted checks, and potential false positives. Dynamic testing in the initial version is limited to test plan creation and is not executed.
- FR-015 [Proposed] Attach an ID in `SEC-001` format, evidence, confidence, impact, priority, countermeasure, verification method, and status to findings.
- FR-016 [Finalized] Create and update `docs/security/security-review.md`, `threat-model.md`, and `security-test-plan.md` (test item IDs in `ST-001` format) according to required content.
- FR-017 [Proposed] Return specification gaps as references to `FR/AC` and confirmation questions so they can be handed off to `mk-spec`.
- FR-018 [Finalized] In `fix`, execute only approved changes and present change diffs, related tests, re-review, residual risks, and rollback plans.
- FR-019 [Proposed] Reference related items if `mk-dependency-audit` and `mk-project-audit` reports exist, omitting and noting overlapping checks.
- FR-020 [Proposed] In response to "Decide for me" (`決めて`), low-risk and reversible design options may be selected, but critical decisions such as permissions, production, data protection, and external transmission require individual approval.

### Non-Functional Requirements
- NFR-001 [Proposed] Default audit behavior is non-destructive. Do not execute cloud changes, deployments, offensive scans, or credential operations.
- NFR-002 [Proposed] Do not leak secret values, personal information, internal URLs, or auth tokens to reports, chat, or external services.
- NFR-003 [Proposed] Perform static reviews possible even offline or without tools installed, and explicitly state uninspectable areas and freshness.
- NFR-004 [Proposed] In large monorepos, split targets and record time, scan targets, and unverified areas.
- NFR-005 [Proposed] Separate severity (technical severity) from remediation priority (P0–P3), and do not conclude "safe" or "compliant" without evidence.

## Data, State & Interfaces
- Inputs: root path, mode, target system, deployment environment, internal security standards, data classification, approval scope. For future `cloud` extension, input account/region each time in principle, while also allowing specification via a project config file that contains no secret values.
- References: `docs/spec/*.md`, `AGENTS.md`, CDK/CloudFormation, API specifications, application code, CI, existing audit reports.
- Outputs: `docs/security/security-review.md`, `docs/security/threat-model.md`, `docs/security/security-test-plan.md`.
- Status: Detected → Needs Confirmation/Confirmed → Remediation Planned → Pending Approval → Fixed → Re-verified. Also explicitly indicate Suspected, Unverified, and Risk Accepted.
- Maintain SEC IDs across re-verification and consolidate duplicate findings. Do not retain secret values.

## Key Points
- [Proposed] Prioritize AWS CDK for IaC support, and distinguish 4 layers: CDK code, synthesized templates, application code, and live environment when needed.
- [Proposed] Operate in two phases as a standard practice: design stage and post-implementation.
- [Proposed] Reference OWASP ASVS, OWASP API Security Top 10, OWASP MASVS, AWS Well-Architected Security Pillar, AWS CDK validation, etc., and record the versions and applicability scope of adopted standards.
- [Proposed] Judge audit rule violations based on actual risk and business requirements. Record reason, approver, and re-evaluation conditions for suppressions, and do not add them without authorization.
- [Proposed] Design live environment review as a future extension and do not execute it in the initial version.

## Notes
- `CDK synth` is not deployment, but it executes CDK application code. Check for side effects and external communications from plugins or custom code.
- Static inspection of CDK/CloudFormation alone cannot guarantee AWS Console changes, actual permission states, or application authorization logic.
- Judge priority for IAM wildcards, S3 public settings, etc., after confirming usage, trust boundaries, and compensating controls.
- Retrieval scope of live Security Hub/Config/GuardDuty results varies depending on service activation, permissions, and configuration.
- Mobile binary inspection, penetration testing, and physical device verification require separate environments, permissions, and specialized verification.
- Even if the audit target is an internal system, do not automatically permit sending source code or configuration information to external services.

## Acceptance Criteria
- AC-001 (FR-001/002): In a mixed CDK + Web API + frontend project, detect targets and make no AWS resource changes in `audit`.
- AC-002 (FR-003/017): From a sharing feature specification, present threats such as unauthorized viewing by other users or permission revocation, along with follow-up questions linked to requirement IDs.
- AC-003 (FR-008/009): From sample CDK containing intentionally broad IAM permissions or public S3, report evidence, impact, and recommended countermeasures.
- AC-004 (FR-010): When `synth` execution has potential side effects, confirm before running and do not run if unapproved.
- AC-005 (FR-011): Even if API Gateway authentication is present, if Lambda object-level authorization is unverified, report the risk as Unverified/Suspected.
- AC-006 (FR-001/012): When `cloud` is specified in the initial version, notify that it is unsupported and do not access AWS APIs.
- AC-007 (FR-013): Identify iOS/Android native and React Native/Flutter, and enumerate applicable perspectives such as token storage, Deep Links, and WebView. Explicitly mark unimplemented platforms as out of scope.
- AC-008 (FR-015/016): Attach SEC ID, confidence, evidence, remediation priority, and status to each finding, and do not output secret values.
- AC-009 (FR-018/020): Even on a `fix` request, do not make unauthorized changes to production settings or IAM; perform only approved fixes and verification.
- AC-010 (FR-019): When an existing dependency audit report can be referenced, do not perform duplicate CVE scans and explicitly cite the reference source.

## Specification Maturity & Design Readiness Assessment
- Assessment: Level 3 (Ready to start initial version design)
- Design Start: Possible (limited to static review of local IaC, Web/API, and mobile)
- Rationale: Answers to Q-001–Q-006 clarified the initial scope, approval boundaries, applicable standards, mobile targets, and dynamic testing policy.
- Unmet Conditions: No critical undecided items blocking initial version design. Details of the future `cloud` mode will be designed separately.
- Caveat: Reconfirm applicable content if actual internal standard documents are provided. When not provided, limit to review as general best practices and do not assert internal compliance.

## Questions & Confirmations
- [x] Q-001 [High] Implement AWS live environment review (`cloud`) from the initial version? (A: Local/CDK only, B: Include read-only cloud as well / Recommended: A first, B later / Impact: FR-012)
    - A: Local/CDK only
- [x] Q-002 [High] How should AWS account/region and internal security standards be specified? (A: User input each time, B: Managed in project config file / Recommended: A as default, allowing B. Do not store secret values / Impact: FR-012, NFR-002)
    - `Recommended: A as default, allowing B. Do not store secret values` please
- [x] Q-003 [High] How far should code changes to CDK/IAM/network settings be permitted in `fix`? (A: Fix proposals only, B: Code fixes allowed after individual approval, but deployment prohibited / Recommended: B / Impact: FR-018)
    - B: Code fixes allowed after individual approval
- [x] Q-004 [High] Are there internal security standards or cloud usage rules to apply to the audit? (Recommended: Specify documents, and judge as general best practices if unprovided / Impact: FR-003–014)
    - Specify documents, and judge as general best practices if unprovided
- [x] Q-005 [Medium] What are the primary technologies for smartphone apps? (A: iOS/Android native, B: React Native/Flutter, C: Both / Recommended: Support both via detection / Impact: FR-013)
    - C: Both
- [x] Q-006 [Medium] Should dynamic security testing be limited to test plans in the initial version? (Recommended: Plan only. Execution requires separate approval in an authorized verification environment / Impact: FR-014)
    - Plan only

## Decisions & Change History
- [Finalized] Q-001: Initial version is local/CDK only. AWS live environment `cloud` review is a future extension.
- [Finalized] Q-002: Specify account/region each time in principle. Config file specification without storing secret values is also permitted (upon `cloud` extension).
- [Finalized] Q-003: Code fixes for CDK/IAM/network are permitted after individual approval. Deployment is prohibited.
- [Finalized] Q-004: Apply internal standard documents if available; otherwise review against general best practices. Do not make definitive internal compliance determinations.
- [Finalized] Q-005: Target both native and cross-platform.
- [Finalized] Q-006: Dynamic security testing in the initial version is limited to plan creation.
- [Finalized] The section's main business is system development on public clouds such as AWS and Web/smartphone app development.
- [Proposed] Make local review of AWS CDK + Web/API the core initial feature, and treat AWS live environment as optional.
- [Proposed] Like other audit Skills, initial audits are non-destructive and fixes require approval.

## Original Request
<details><summary>Original Request</summary>

As our section's work,

・System development on public clouds such as AWS

・Web apps and smartphone apps

are the main areas. Based on this and our conversation so far, please create the specification for the mk-security-review skill.

</details>

# License, Contribution, Governance, and Security Remediation

**Status:** Draft policy proposal for maintainer and public review  
**Scope:** OneXQPlus-OpenWorks / 1xqplus-open-standards  
**Important:** This document does not change the existing license grants or create a contributor agreement by itself.

## 1. Existing license model

The repository currently maps:
- Original software source code to Apache License 2.0.
- Original specifications and documentation to CC BY 4.0.
- Third-party materials to their own applicable notices and licenses.

This dual-license model remains unchanged in this remediation proposal.

## 2. Rights and provenance register

Before accepting a contribution, maintainers SHOULD record:
- File/path and material type.
- Author/contributor or source project.
- Whether the material is original, adapted, generated, or third-party.
- Applicable license and SPDX identifier where available.
- Required copyright and attribution notices.
- Source URL and exact version/commit for adapted third-party material.
- Whether any patent, trademark, or data rights concern has been raised.
- Reviewer and decision date.

No third-party material should be copied into the repository until its provenance and license compatibility have been checked. Public availability is not a license.

## 3. Contributor rights process

### Proposed default: Developer Certificate of Origin (DCO) 1.1

The project should evaluate adopting DCO 1.1 with sign-off on each contribution as the initial lightweight provenance attestation. DCO is intended to record that contributors have the right to submit their work under the applicable project license; it does not transfer copyright ownership.

Before adoption, maintainers must:
1. Review the official DCO text and its applicability to both code and documentation contributions.
2. Decide whether one sign-off can accurately cover the repository's Apache-2.0 and CC BY 4.0 contribution paths.
3. Publish the exact DCO text and explain the sign-off process.
4. Add a documented verification method (for example, a DCO check) and test it on a non-protected branch.
5. Define an exception and correction process for mistaken or missing sign-offs.

Until those steps are approved and implemented, DCO is a proposal only. Existing CONTRIBUTING.md contribution terms remain the current repository guidance. Do not claim DCO enforcement.

A CLA should not be introduced by default. If future legal review finds that additional copyright or patent permissions are necessary, propose a separate CLA with explicit scope and approval before adoption.

## 4. Patent and trademark policy

The current dual-license notices do not create an explicit patent grant for specification implementers. Before Candidate or Stable status, maintainers should choose and publish a patent policy after legal review.

The decision record must address:
- Whether a patent grant is intended.
- Who grants it and to whom.
- The scope of claims and implementations covered.
- Defensive termination or retaliation provisions, if any.
- Contribution-related patent representations.
- Compatibility with the existing code and documentation licenses.

Do not imply that Apache-2.0's patent provisions automatically cover separately licensed CC BY 4.0 specification text. Do not use third-party marks or imply affiliation.

## 5. Governance decision controls

Adopt the following as the proposed minimum operating process:

- **Maintainer:** administers the repository and applies recorded decisions.
- **Reviewer:** evaluates technical, security, legal, or editorial scope; must disclose material conflicts.
- **Contributor:** proposes changes and identifies provenance and compatibility impact.
- **Community participant:** may comment but does not receive repository permissions by participating.

Decision classes:
- Editorial: one maintainer approval.
- Technical or compatibility-affecting: public rationale and at least one qualified review.
- Security-sensitive: private report handling, restricted disclosure, and maintainer decision.
- License, patent, governance, or status change: explicit maintainer decision with public rationale and a review period.

For material technical decisions, record the issue/PR, options considered, decision, rationale, dissent or unresolved risks, and effective version.

Before adding maintainers or granting write access, verify identity, relevant contribution history, willingness to accept responsibilities, conflict disclosures, and least-privilege need. Use no shared accounts.

## 6. Review and release lifecycle

Use these lifecycle meanings consistently:
- **Draft:** incomplete proposal; no stable compatibility claim.
- **Review:** content and test package are ready for public technical review.
- **Candidate:** blocking findings resolved and conformance evidence available; still subject to final review.
- **Stable:** explicitly approved release with version, compatibility, support, and deprecation policy.

A status change requires a reviewed pull request and a recorded maintainer decision. CI success alone cannot change specification status.

## 7. Security reporting and response process

The existing private reporting address remains the reporting channel. The project should adopt the following workflow:
1. Acknowledge receipt when practical, without promising an SLA until maintainers have committed response capacity.
2. Triage impact, affected versions, exploitability, and whether secrets or personal data are involved.
3. Coordinate a private fix and test.
4. Prepare an advisory and release/mitigation guidance.
5. Publish disclosure after affected users have a reasonable mitigation path.
6. Record a sanitized post-incident summary.

Never request secrets or personal data in public issues. Do not publish exploit details before coordinated disclosure. No response-time guarantee is made by this proposal.

## 8. Conflict of interest and reviewer integrity

Reviewers should state relevant employment, financial, project, or authorship conflicts. A contributor should not be the sole approver of their own change. If an independent reviewer is unavailable, the PR remains unmerged for changes requiring independent review.

External reviewers do not receive write access by default. Review participation and repository permission are separate decisions.

## 9. Adoption checklist

- [ ] Confirm license scope and file-level exceptions.
- [ ] Establish and maintain the provenance register.
- [x] Adopt DCO 1.1 prospectively; publish exact text, contribution instructions, and automated enforcement baseline.
- [ ] Commission legal review of patent-policy options before Candidate/Stable.
- [ ] Publish maintainer roles, decision classes, conflict process, and status lifecycle.
- [ ] Document security triage ownership and realistic response capacity.
- [ ] Add automated checks only after their behavior is tested and documented.
- [ ] Obtain independent review of the resulting policy.

## 10. Non-goals

This proposal does not transfer contributor copyright, grant patent rights, create a CLA, promise a security SLA, appoint maintainers, grant write access, or alter the current dual-license model.

# NCVES Engineering-to-Auditor Handoff — FND-004

Handoff ID: NCVES-FND004-ENG-HO-001
Finding: NCVES-ENG-RESEARCH-FND-004
Scope: B06 source identity / SHACL editions
Engineering status: REMEDIATION CRITERIA MET / ORIGINAL SOURCE INTENT UNKNOWN / PENDING INDEPENDENT AUDITOR RETEST
Verification baseline HEADs: NCVES 4ddea47ebd5dd9bdc97746650c91a031dcb150eb; Documents e1bbc6bcfa9060f2468b42a00110767851a03c04.
Normative effect: NONE

## Original finding
B06 source S-04 labels the source “SHACL 1.2 Core” while the supplied URL `https://www.w3.org/TR/shacl-core/` identifies the 2017 SHACL Recommendation.

## Root cause
The bibliography title was updated to SHACL 1.2 Core while the URL remained the older Recommendation URL. The original source intent cannot be inferred from that mismatch alone.

## Changed/corrective artifacts and before/after SHA
- Original B06 report Rev0.1.0: 86a76c3869a8cedd0d8316cd4b202e3e7b52ebbd (unchanged).
- Original B06 matrix Rev0.1.0: 41aaf6970e89b8998423d96d664422b26ab4eb7b (unchanged).
- Source Identity Correction Addendum 001: be5a8f70854283fef95ab3265ea6a7debd354bbe.
- Corrected B06 report Rev0.2.2: e8dfa7b64495426086cf309ce3da49ad69fa286d.
- Corrected B06 matrix Rev0.2.1: 67f6a6f620b1bff91d7dc48c9895205d66aaa25a.
- B06 source register SYS051-SYS062: 6cde84b90fd99cdfcbb0c7284cd7d3b11acc5dd9.
- Review matrix SYS051-SYS062: 6df83535650c5e56ce099da9e836e87188cdfa8d.
- Active Evidence Index 005: a2b3790c8ac25203ad9ed4178cb09a26a7fa30a7.

## Remediation
The source register now preserves three distinct records:
- B06-S-04-REPORTED: historical mismatch.
- B06-S-04-STABLE: W3C SHACL Recommendation, 2017-07-20, exact dated URL.
- B06-S-04-WD: SHACL 1.2 Core Working Draft, 2026-12-17, separate non-final document.

Corrected active matrix rows SYS-052, SYS-058 and SYS-061 use B06-S-04-STABLE because that is the edition identified by the originally cited URL. SYS-049 and SYS-050 do not cite SHACL. The Working Draft is not retroactively substituted.

## Tests executed / actual results
NCVES-B06-SHACL-SOURCE-004: PASS (manual source identity and repository traceability check).
- W3C 2017 URL directly identifies SHACL Recommendation, dated 2017-07-20.
- W3C SHACL 1.2 Core page identifies a Working Draft dated 2026-12-17 and links the 2017 Recommendation as the latest Recommendation.
- Source register and affected matrix rows use the correct distinct IDs.
- SYS-049/050 E-01/E-02 do not cite SHACL.
- Source identity addendum, corrected matrix, source register, review matrix and index were fetched from NCVES and Documents; exact blob SHA and complete content match.

No software test, validator, CI or product test is claimed.

## Remaining limitations / Owner dependencies
Original researcher intent remains UNKNOWN. SYS-052/058/061 remain preliminary/underspecified; this handoff only addresses source identity and traceability. Independent Auditor must decide closure. Owner approval is required before normative promotion.

Evidence: Audit032 Findings Register blob 21adf3ed783ea5457be36d28ac9319a8b6772e27; corrected artifact blobs above.

Exact verification baseline commit: NCVES 4ddea47ebd5dd9bdc97746650c91a031dcb150eb; Documents e1bbc6bcfa9060f2468b42a00110767851a03c04.
Handoff publication commit: see Sync Manifest Addendum 123.

End of FND-004 handoff.

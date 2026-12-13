---
id: eva-003-deterministic-validation
title: "EVA-003 · Deterministic Validation"
sidebar_label: "096 · Deterministic Validation"
sidebar_position: 96
description: "Reject candidates violating explicit domain invariants."
---

# Chapter 096 · EVA-003 · Deterministic Validation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EVA-003 |
| Name | Deterministic Validation |
| Alternative names | Business invariant checks, executable acceptance rules |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Verification, Evaluation and Quality |
| Secondary classifications | Reconciliation, data integrity |
| Technical lineage | Executable assertions and domain validation |
| Maturity | Practiced |
| Implementation complexity | Low for local sums, medium for versioned cross-record rules |
| Architecture layer | Application service before downstream acceptance |
| Supported autonomy | A0 diagnostic or A1 recommendation, independent of posting rights |
| Typical latency impact | One pass over invoice lines plus source lookup |
| Typical cost impact | Local arithmetic, evidence acquisition and exception handling |

**Five-minute assessment.** Ask the customer for a document that passed extraction and still had to be reversed. Write the smallest assertion that would have caught it. For an invoice with a duplicated line, “the amounts add up” is insufficient. The set of source lines and their multiplicities matter too.

## 2. Intent (The "Why")

Reject a candidate when a rule with a definite answer fails. Make the rule, its inputs and the reason for failure reproducible so another engineer can reach the same decision without consulting a model.

A structured extraction can contain valid integers that disagree with each other. Asking a model to reconsider the arithmetic adds variability where an exact comparison exists. A deterministic check establishes only the invariants it evaluates. Two incorrect amounts can offset each other perfectly.

## 3. Motivation & Use Cases (The "When")

A distributor receives supplier invoices as scanned attachments. The current workflow sends records with valid field types to an operator who compares line amounts and the printed total. The operator spends much of the afternoon adding numbers already present in the system. One duplicate row recently passed because an omitted row had the same value.

### Real-World Scenario

The pilot accepts only a narrow class of INR invoices. Each line carries a final inclusive amount. There are no header adjustments, separate taxes, credits or exchange conversions. The intake team supplies a verified manifest of line identifiers and a separately checked printed total. The assistant extracts the individual amounts.

For document V17, the manifest lists L1 and L2. Their source amounts are ₹80.00 and ₹45.00. The verified header says ₹125.00. The application stores these as 8000, 4500 and 12500 paise. An extracted second line of 4499 must fail even when a model describes the difference as immaterial.

A passing record goes to the existing accounts-payable workflow. A failed one goes to a correction desk with the first applicable error code. Compare staff minutes per correctly reconciled document, wrong records accepted and the age of exceptions against manual checking.

### When to Use

Choose this pattern when the business can specify exact units, admissible values, identities and equality rules. It fits allocation totals, mutually exclusive workflow states, inventory conservation and required links between related records. Prefer checks with a clear source of truth and a named owner for policy changes.

### When Not to Use

Do not use arithmetic to infer that goods arrived or a supplier deserves payment. Exclude invoice classes whose rounding, discounts or tax semantics have not been agreed. If no independent header exists, report internal consistency only and route source verification separately.

### Preconditions and Dependencies

Obtain the approved document profile, stable source IDs, a trusted manifest and header revision, currency units, input limits and an exception queue. Establish whether blank, zero and absent amounts have different meanings. Here zero is legitimate, a blank is invalid and an absent expected line is a coverage defect.

### Simpler Alternatives

Use a database constraint for a single-row rule and native accounting software for posting rules it already enforces. Prefer direct import of a verified supplier feed over extracting a rendered copy. Place a separate validator ahead of the workflow when candidates arrive from several extractors and need the same independent checks.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Output |
|---|---|---|
| Intake adapter | Document profile and immutable version | Eligible source reference |
| Manifest service | Verified line IDs and printed total | Trusted comparison snapshot |
| Extractor | Candidate amounts | Structured document |
| Validator | Rule order, units and bounds | Pass or stable reason code |
| Correction desk | Resolution against original image | New revision or exclusion |
| Posting workflow | Independent authorization | Accounting receipt |

```mermaid
flowchart TD
  A["Invoice snapshot"] --> B["Line extractor"]
  A --> C["Independent manifest"]
  B --> D["Strict decoder"]
  D --> E["Identity and amount checks"]
  C --> E
  E --> F["Reconcile sum and header"]
  E -->|Invalid| G["Correction desk"]
  F -->|Mismatch| G
  F -->|Pass| H["Existing approval workflow"]
```

The two input paths meet at a version boundary. The manifest must describe the same document revision as the candidate. Generating both records by copying the candidate would turn the independent comparison into an identity. The correction desk issues a new revision instead of editing a prior verdict.

## 5. Collaboration & Execution Flow (The "How")

1. Resolve the tenant and immutable source version outside the candidate.
2. Check the document profile and load its verified comparison record.
3. Decode with duplicate-key rejection and validate the closed field set.
4. Check currency, integer bounds, list length, known line IDs and uniqueness.
5. Compare the observed set with the manifest. Sum amounts and compare with the candidate total.
6. Compare the candidate total with the independent header. Bind the result to both versions and the rule revision.

### Successful Execution

The extractor returns L2 before L1. Both identifiers belong to the manifest and occur once. Addition yields 12500 regardless of order. The candidate header and verified print agree. The workflow records a pass and presents the document for the next control. Reordering the rows preserves this result.

### Failure and Recovery Path

The second extraction returns L1 twice with 8000 and 4500. Summation alone would pass. The validator stops at duplicate before the amount can be added twice. The correction desk locates a copied row in the scan, re-extracts the affected region and submits a new revision.

A different record reports 8000 and 4400 with a candidate total of 12400. It balances internally and fails source_mismatch. If the header service is unavailable, hold the record as unverified. Never substitute the candidate header for the missing reference.

### Termination Conditions

Return the first failing rule in documented evaluation order. Permit one correction attempt per intake task before assigning unresolved work to a specialist. Repeating the same pure function on unchanged inputs cannot improve the result. Revalidate whenever the candidate, reference or rules change.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Use ten minutes to classify real document types, ten to reproduce the duplicate and wrong-header cases and ten to create offsetting errors. Have the customer name the control that should catch that last defect. If nobody can, document the remaining risk before proposing automation.

### Implementation Strategy

Keep the comparison pure. A shell around it authenticates the caller, limits request bytes, obtains the manifest and stores a decision. The lab passes a trusted configuration containing one reference record. Python integers avoid floating-point comparisons. Convert source decimal strings to minor units using an explicit scale before calling the function and reject excess precision for this profile.

### State Model

The candidate contains a currency string, a list of two-element arrays holding a line ID and integer amount, and an integer total. The trusted configuration includes a closed list of distinct line IDs, expected currency, printed total and limits. Validate the configuration at ingestion. A duplicate in the manifest is a source defect and must be rejected before conversion to a set.

Persist the source revision, candidate digest, manifest digest, rule version, outcome and timestamp in the workflow. Keep original values available to authorized reviewers through references.

### Input and Output Contracts

```json
{"currency":"INR","lines":[["L1",8000],["L2",4499]],"total":12500}
```

```json
"sum_mismatch"
```

The result vocabulary is shape, currency, amount, lines, unknown_line, duplicate, incomplete, sum_mismatch, source_mismatch and pass. Reject extra properties. The fixture accepts at most 100 lines and 10,000,000 minor units per amount including the total. The decoder raises on duplicate JSON keys before domain checking. Quarantine malformed payloads separately.

### Prompt Design

```text
System: Transcribe the invoice into the supplied minor-unit format.
Task: For each supplied source line preserve its exact identifier and
read its displayed final amount. Read the printed header separately.
Return JSON with currency, lines as pairs of ID and integer paise,
and total in paise. Do not adjust numbers to make the invoice balance.
If any amount is unreadable, return the single token REVIEW instead.
Source lines and header: {{document_regions}}
```

Direct transcription limits silent corrections. An adapter routes REVIEW to staff before JSON decoding. The assistant never sees the independent comparison values. Even a confident transcription goes through the same executable rules.

### Control Logic

```text
Reject unsupported document profiles or missing comparison records
Decode the candidate without silently overwriting repeated names
Check every expected identity exactly once and accumulate integer amounts
Require computed sum = proposed total = verified total
Record the decision against the exact input versions
```

Line identity and arithmetic are independent checks. A passing total cannot compensate for an unknown identifier.

### Reference Implementation

```python
def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate key")
        obj[key] = value
    return obj

def validate(doc, cfg):
    if type(doc) is not dict or set(doc) != {"currency","lines","total"}:
        return "shape"
    if doc["currency"] != cfg["currency"]:
        return "currency"
    lines = doc["lines"]
    def amount(x):
        return type(x) is int and 0 <= x <= cfg["max_minor"]
    if not amount(doc["total"]):
        return "amount"
    if type(lines) is not list or not 1 <= len(lines) <= cfg["max_lines"]:
        return "lines"
    seen = set()
    subtotal = 0
    for line in lines:
        if type(line) is not list or len(line) != 2:
            return "shape"
        key, value = line
        if type(key) is not str or key not in cfg["line_ids"]:
            return "unknown_line"
        if key in seen:
            return "duplicate"
        if not amount(value):
            return "amount"
        seen.add(key)
        subtotal += value
    if seen != set(cfg["line_ids"]):
        return "incomplete"
    if subtotal != doc["total"]:
        return "sum_mismatch"
    if doc["total"] != cfg["printed_total"]:
        return "source_mismatch"
    return "pass"
```

The exact type test rejects booleans, which Python otherwise treats as integer subclasses. The decoder hook sees the original key pairs before they become a dictionary. Once an upstream parser has discarded a repeated name, the validator cannot recover that evidence.

### Tool and Integration Contracts

Expose `check(document_ref, candidate_ref, rule_version)` as a read-only operation over tenant-authorized snapshots. Return the verdict and checked digests. Treat a changed manifest as a conflict. Cache only by all relevant digests and rule version.

For a sample 500-millisecond manifest deadline, allow a single retry within the overall request budget. A timeout creates a pending verification task. The downstream writer must verify the same candidate digest when consuming a pass and use its own idempotency key for posting.

### Production Controls

Bound bytes and nesting before decoding, then enforce row counts and amount ceilings. Use a consistent snapshot for the whole check. Persist exceptions once per candidate and rule version. Track reject rates by supplier and document profile. A surge in unknown lines after a template change warrants suspending that profile. Disable automated forwarding while retaining the manual process during rollback.

### Testing and Evaluation

The seventh fixture changes the lines to 7999 and 4501. Both errors cancel. The validator passes because the manifest certifies identity and the header certifies the sum. To detect allocation errors, acquire independent line amounts or compare each item with the order and receipt under an agreed matching policy.

The companion varies both amounts and the proposed header by minus three through plus three paise. Of 343 combinations, seven pass. One is unchanged and six contain offsetting errors. Report these six as a deliberate limit in the demonstration. Include duplicated JSON keys, booleans, swapped order and unsupported currencies in regression testing.

For a pilot require every seeded invariant violation to be blocked and every supported clean fixture to pass. Measure false holds and independently sampled line-level errors as separate outcomes. Compare staff time with the existing desk on matched supplier batches, including time spent obtaining the manifest.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-003-deterministic-validation
sh verify.sh
python3 main.py
```

Expect pass, sum_mismatch, duplicate, incomplete, source_mismatch, currency and pass. In a disposable fixture change the final L2 amount from 4501 to 4502. The last pass becomes sum_mismatch. Restore the file before replaying the packaged comparison.

## 7. Trade-offs & Consequences

A rule makes a promise within its input assumptions. The more consequential the downstream action, the more important it becomes to identify precisely what the promise excludes.

### Advantages

- Every failure can be reproduced against a fixed source and rule version.
- Arithmetic requires no additional model calls.
- Stable codes let operations group recurring problems and correct supplier templates.

### Disadvantages

Rules require maintenance when document classes change. Strict rejection can overwhelm a desk after a supplier rollout. Independently verifying the header and identities may consume most of the time saved by automated addition.

### Failure Modes and Mitigations

| Failure | Detection | Recovery |
|---|---|---|
| One row copied over another | Duplicate identifier | Review source regions |
| Model changes header to match rows | Independent total differs | Recheck printed header |
| Equal and opposite errors | Line-level audit | Add independent item matching |
| Stale pass reused | Digest mismatch | Revalidate current candidate |
| Legitimate adjustment omitted from profile | Concentration of false holds | Separate profile and obtain policy approval |

### Cost and Performance Implications

For n lines the set-based pass requires expected linear time and linear auxiliary space. For 1,000 documents, replacing 45 seconds of manual arithmetic each saves at most 12.5 hours. If 100 exceptions take three minutes each and manifest preparation averages 20 seconds per document, about 1.94 hours remain before implementation and support costs. Measure those inputs before estimating a return.

### Security and Governance Implications

Resolve the reference through a tenant-scoped service. Do not allow the extractor to supply its own trusted configuration. Restrict access to document images, log reason codes instead of supplier details and preserve the rule owner and approval history. A reconciliation result cannot grant payment authority.

### Production Readiness Checklist

- [ ] Define supported currency, scale, tax treatment and exclusions.
- [ ] Verify the independence and revision of the header source.
- [ ] Demonstrate a duplicate row that still balances.
- [ ] Show the customer the offsetting-error case.
- [ ] Block a downstream write when the candidate changes after validation.

### Architectural Verdict

Use deterministic validation wherever the invariant is explicit. Describe the result as reconciled under a named rule set. Require independent line matching before claiming that every allocation is correct.

## 8. Related Patterns

The boundary between record structure and business meaning determines where each control belongs.

### Complementary Patterns

[Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) restricts the record format. [Tool Result Validation](049-tol-006-tool-result-validation.md) checks the reference response. [Maker-Checker](093-hum-006-maker-checker.md) separates preparation from approval where required.

### Alternative Patterns

Use [LLM-as-a-Judge](095-eva-002-llm-as-a-judge.md) for interpretive quality such as the clarity of an exception note. Retain human inspection for uncertain source images.

### Conflicting Patterns

A confidence threshold cannot waive an arithmetic mismatch. Asking a generator to change the printed total until validation succeeds destroys the evidence the check was meant to protect.

### Pattern Variants

A fail-fast validator returns one code. A diagnostic validator collects independent failures to reduce correction cycles. A streaming validator bounds memory by using a fixed manifest index and recording which identifiers have appeared.

### Pattern Composition Example

Decode the invoice, verify manifest coverage and reconcile amounts. Send failures to the correction desk. Chapter 097 uses estimated extraction risk to prioritize additional review among otherwise eligible records, including the offsetting-error risk demonstrated here.

### Further Reading

- [JSON Schema 2020-12 validation vocabulary](https://json-schema.org/draft/2020-12/json-schema-validation) defines structural and numeric assertions. This example implements cross-record reconciliation in application code.
- [Python documentation on repeated names in JSON](https://docs.python.org/3/library/json.html#repeated-names-within-an-object) explains the default treatment of repeated names and the pairs hook used here.

[Open the companion project](../../patterns/eva-003-deterministic-validation/README.md)

---

[← Previous](095-eva-002-llm-as-a-judge.md) · [Contents](../../README.md) · [Next →](097-eva-004-confidence-based-routing.md)

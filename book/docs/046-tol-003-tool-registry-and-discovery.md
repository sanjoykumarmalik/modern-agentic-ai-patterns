---
id: tol-003-tool-registry-and-discovery
title: "TOL-003 · Tool Registry and Discovery"
sidebar_label: "046 · Tool Registry and Discovery"
sidebar_position: 46
description: "Publish versioned capabilities for runtime lookup."
---

# Chapter 046 · TOL-003 · Tool Registry and Discovery

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-003 |
| Name | Tool Registry and Discovery |
| Alternative names | Capability catalog, versioned tool directory |
| Primary type | A · Adaptation of service discovery |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Lifecycle management, scoped metadata publication |
| Technical lineage | Service registries and protocol-level tool listing |
| Maturity | Established |
| Implementation complexity | Medium for versioned publication and filtered reads |
| Architecture layer | Platform control plane and runtime discovery client |
| Supported autonomy | A0 listing, A1 subsequent selection |
| Typical latency | Registry lookup and pagination, often amortized by scoped caching |
| Typical cost | Metadata storage, validation and reads, no model required for listing |

**Five-minute assessment.** Ask two application teams which version of the order tool is available right now. If one reads a prompt file and another inspects a deployment manifest, ask how either learns that a version has been withdrawn. A registry needs a publication rule and a withdrawal path as much as a search endpoint.

Chapter 045 assumed a trusted catalog. This chapter defines how an operation becomes discoverable and how the client knows whether a list is complete.

## 2. Intent (The "Why")

Publish reviewed, versioned capability metadata through a common discovery boundary. Give each caller a consistent view of the entries it is permitted to discover.

Hard-coded tool descriptions become stale when teams ship independently. A model cannot infer availability from a name it saw earlier. A registry provides a service-owned source for discovery. It does not prove that a listed endpoint is healthy or that the current user may act on a particular order.

## 3. Motivation & Use Cases (The "When")

A distribution platform replaces its first order-status connector and adds carrier tracking. The finance team also publishes invoice lookup, which the ordinary delivery desk must not discover.

### Real-World Scenario

The original deployment process edits every assistant's prompt by hand. One team still advertises the retired order contract. Another advertises parcel version 2 while it is in draft. A desk operator receives different suggestions for the same customer depending on which assistant handled the request.

The FDE establishes a release snapshot with one active version per logical operation for this client profile. The desk sees order version 2 and parcel version 1. Finance-only invoice metadata is excluded. A draft can be tested in a separate environment without entering the production list.

Measure time from approved publication to consistent discovery, calls referencing retired versions, incomplete catalog reads and visibility defects by role. A newly visible entry is a deployment milestone. It is not a business outcome until a consumer can invoke it correctly.

### When to Use

Use a registry when multiple teams own operations, clients change independently or capabilities differ by role and release. It also helps when the platform must withdraw a tool without rebuilding every assistant.

### When Not to Use

Avoid a network catalog for a single application with two fixed, co-deployed functions. A checked local manifest can provide deterministic behavior with fewer dependencies. Do not use discovery as an unrestricted directory of every internal endpoint.

### Preconditions and Dependencies

Assign owners for operation names, schemas, lifecycle transitions and entitlements. Define a version policy, release validator, immutable snapshot identifier and client refresh behavior. Establish a separate execution-time policy check for operations that may be withdrawn after discovery.

### Simpler Alternatives

Start with a reviewed file packaged with the application. Include an active flag, version and owner. Add remote lookup when independent release timing or per-caller visibility justifies the availability and consistency costs.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Tool owner | Propose metadata | Contract, examples | Draft descriptor | Version history | Misleading entry |
| Publisher | Validate complete release | Drafts, retirements | Immutable snapshot | Publication epoch | Mixed versions |
| Policy service | Bound visibility | Principal, purpose | Granted names | Grant revision | Unauthorized discovery |
| Registry | Filter and paginate | Snapshot, grants | Scoped page | Sorted index | Missing operation |
| Client | Assemble consistent view | Pages and cursor | Candidate catalog | Scoped cache | Stale selection |
| Gateway | Check before dispatch | Pinned operation | Allow or deny | Live enforcement | Retired tool used |

```mermaid
flowchart TD
  A["Owner submits descriptor"] --> B{"Release passes validation?"}
  B -->|No| Q["Quarantine candidate"]
  B -->|Yes| C["Publish immutable snapshot"]
  C --> D["Bind caller and epoch"]
  G["Current grants"] --> D
  D --> E["Filter and sort visible entries"]
  E --> F["Return one page"]
  F --> H{"More pages?"}
  H -->|No| I["Install complete scoped view"]
  H -->|Yes| J{"Same snapshot and permission revision?"}
  J -->|Yes| F
  J -->|No| K["Discard partial view"]
  K --> D
  I --> L["Select and recheck before use"]
```

Publication validates the whole candidate before activating it. The read path filters before pagination so hidden tools do not occupy visible positions. A client discards a partial view when the binding changes. A bounded retry policy prevents the refresh loop from running indefinitely.

## 5. Collaboration & Execution Flow (The "How")

The synthetic snapshot at epoch 7 contains five rows. The desk has two grants and requests one item per page.

### Successful Execution

1. The publisher receives retired order version 1, active order version 2, active parcel version 1, draft parcel version 2 and active invoice version 1.
2. The release check verifies unique name and version pairs and at most one active contract for each logical name.
3. The client requests the initial page at epoch 7. The registry applies the desk grants and orders the surviving active names alphabetically.
4. The first page contains order version 2 and continuation offset 1. The client keeps it in a temporary buffer.
5. The second request uses the same epoch and offset 1. It returns parcel version 1 and no further cursor.
6. The client installs the complete pair as a unit. A selector can now consider both entries. Invocation still checks the chosen contract and current authority.

### Failure and Recovery Path

Suppose a new release appears between pages. Case 3 illustrates a stale request. The registry returns stale without a page. The client must discard the previous partial list. Appending a new second page can skip an operation or duplicate one after the sort order changes.

Case 4 declares two active versions of order. Under this client's one-active-version rule the publication is invalid. Keep serving the last approved snapshot if it remains authorized. Ask the owner to explicitly retire one version or publish a different client compatibility profile.

### Termination Conditions

The local function validates no more than 100 entries and returns one page per call. It rejects invalid shapes, duplicate pairs, active-version conflicts, bad offsets and stale epochs. An empty authorized catalog is a successful empty result. It must not trigger a fallback to the full directory.

In production bound page count, total metadata bytes, refresh attempts and elapsed time. Detect a repeated cursor or unchanged partial list. Stop on revocation, cancellation or operator intervention. No model tokens are needed for enumeration. Any optional explanation step has its own output and spend limit.

## 6. Implementation & Prompt Mechanics

Keep publication semantics separate from the protocol used to deliver a listing. A protocol can transport a catalog without defining the organization's approval policy.

### Implementation Strategy

Create an immutable descriptor per operation version. Include a stable ID, owner, purpose, input and output schemas, effect class, support contact and adapter reference. Review examples and descriptions alongside executable adapter changes. Never repurpose a retired version for a different contract.

Build an index off the active path. Check uniqueness and compatibility, then switch a single active pointer conditionally. The simulator performs these checks on fixture rows at read time so defects can be reproduced locally. A deployed service should validate once at publication and use an immutable indexed result for reads.

### State Model

```python
from typing import NamedTuple

class CatalogKey(NamedTuple):
    tenant: str
    principal_scope: str
    grant_revision: str
    publication_epoch: int
    client_profile: str

class DescriptorRef(NamedTuple):
    logical_name: str
    version: int
    schema_digest: str
    adapter_revision: str
```

Pin the page size, filter and ordering to the cursor as well. A change to grant membership can change positions even when the publication epoch stays fixed. Reject continuation under a different binding. The lab models the epoch check with constant grants.

### Input and Output Contracts

Each record contains epoch, cursor and entries. Epoch is the requested snapshot generation. Cursor is a zero-based offset in an already authenticated snapshot. Entries are triples of operation ID, positive integer contract version and lifecycle state active, draft or retired. Only one active version per name is permitted in this exercise.

A result contains status, tools and next. Ok supplies a sorted page of visible name and version pairs plus the next offset or null. Stale, invalid and conflict disclose no entries. The trusted fixture pins the current epoch and grants. Real clients must receive opaque scope-bound cursors.

```json
{
  "epoch": 7,
  "cursor": 0,
  "entries": [
    [
      "invoice",
      1,
      "active"
    ],
    [
      "parcel",
      1,
      "active"
    ],
    [
      "parcel",
      2,
      "draft"
    ],
    [
      "order",
      1,
      "retired"
    ],
    [
      "order",
      2,
      "active"
    ]
  ]
}
```

The expected result follows.

```json
{
  "status": "ok",
  "tools": [
    [
      "order",
      2
    ]
  ],
  "next": 1
}
```

The caller in a live service supplies a discovery request and opaque continuation token. It cannot submit registry entries or assert grants. The fixture places the snapshot beside the cursor solely to make publication and listing checks reproducible.

### Prompt Design

Discovery itself is deterministic. A support console may use an optional explanatory prompt after filtering.

```text
System
Explain which operations are visible in this approved catalog page.
List only the supplied operation IDs and versions. Do not infer access
to any record, name tools absent from the page, or propose execution.
When more is true, state that the listing is incomplete.
Task
Visible entries: {{entries_json}}
More: {{more_json}}
```

The more flag is derived from the continuation field. Check every returned identifier against the page. A direct table is preferable for an exact inventory. Do not let generated descriptions become authoritative registry entries.

### Control Logic

```text
validate a proposed complete release before activation
bind caller, policy revision and immutable snapshot
resolve active versions and apply discovery grants
sort by stable identity
return a bounded page and scoped continuation
install the client view only after the last consistent page
```

Treat a change notification as a signal to refresh. It is not the new catalog. A client must be able to recover after a missed notification through a fresh listing.

### Reference Implementation

The following Python function accepts a synthetic trusted snapshot. Each test case is independent. The numeric offset is a local convenience and does not implement a secured remote continuation token.

```python
import json
import re
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, tools=[], next=None)

    size, grants = cfg["page_size"], cfg["grants"]
    if (type(size) is not int or not 1 <= size <= 20
            or type(cfg["epoch"]) is not int or cfg["epoch"] < 1
            or type(grants) is not list or any(type(k) is not str for k in grants)):
        raise ValueError("invalid registry policy")
    if (type(x) is not dict or set(x)!={"epoch","cursor","entries"}
            or type(x["epoch"]) is not int or type(x["cursor"]) is not int
            or x["cursor"] < 0 or type(x["entries"]) is not list
            or len(x["entries"]) > 100):
        return stop("invalid")
    if x["epoch"] != cfg["epoch"]:
        return stop("stale")
    active, seen = {}, set()
    for row in x["entries"]:
        if type(row) is not list or len(row)!=3:
            return stop("invalid")
        key, version, state = row
        if (type(key) is not str or not re.fullmatch("[a-z]{1,24}",key)
                or type(version) is not int or version < 1
                or state not in ("active","draft","retired")):
            return stop("invalid")
        if (key,version) in seen or (state=="active" and key in active):
            return stop("conflict")
        seen.add((key,version))
        if state=="active":
            active[key]=version
    visible = [[k,v] for k,v in sorted(active.items()) if k in grants]
    i = x["cursor"]
    if i and (i >= len(visible) or i % size):
        return stop("invalid")
    end = i + size
    return dict(status="ok", tools=visible[i:end],
                next=end if end<len(visible) else None)
```

### Tool and Integration Contracts

Use `publish(expected_epoch, reviewed_descriptors) -> NewEpoch` for control-plane updates and `list_tools(scope, cursor) -> Page` for runtime reads. Authenticate publication independently from discovery. Use a stable release request ID to reconcile an uncertain activation before attempting another write.

The June 2025 MCP tools specification describes listing tools and optional list-change notifications. An adapter can translate a filtered snapshot into protocol descriptors. This chapter's epoch, one-active-version policy and scope binding are application decisions. The simulator is not an MCP server.

### Production Controls

Keep visibility and execution revocation separate. A client may still possess old metadata after withdrawal. The gateway must deny calls to a revoked entry immediately under the current policy. Avoid relying solely on a client cache lifetime for urgent withdrawal.

Limit refresh concurrency and introduce jitter to avoid simultaneous reloads after a change. Track publication age, stale-page rate, cache age and invocation failures by contract version. Protect hidden names in diagnostics. Roll back by publishing a new epoch referencing the last valid descriptors after confirming that the older adapter is still supported.

### Testing and Evaluation

The evaluator permutes the five fixture rows in all 120 orders. Both pages must reconstruct exactly order version 2 and parcel version 1. Additional tests cover a grant withdrawal, invalid page size and a change of epoch after page one.

**Thirty-minute engineering assessment.** Increase page size to two and compare the complete result with the original two-page read. Insert a second active order version. Verify that no partial catalog escapes. Then remove the parcel grant between page requests. The local offset alone cannot prove permission continuity. Specify the missing grant-revision binding for a production adapter.

Require zero undiscoverable entries exposed, exact-once coverage of each visible version within a snapshot and rejection of stale cursors. Compare refresh time and stale calls with the team's previous static-manifest release process. Test a client that misses a change notification.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/tol-003-tool-registry-and-discovery
python3 -m src.demo
sh scripts/check.sh
```

The first two records form a complete listing. Case 3 returns stale. The evaluator reports 120 snapshot orderings. All releases are in-memory fixtures and no external publication occurs.

## 7. Trade-offs & Consequences

Independent publication reduces client coordination at the cost of another versioned service.

### Advantages

Tool owners can publish within a common contract. Clients can discover newly approved capabilities without embedding a full inventory in their prompts. A consistent snapshot makes failed selections easier to reproduce.

### Disadvantages

A registry outage can block new sessions. Permission changes complicate caching and continuation. Metadata maintenance requires engineering ownership. Publishing too many similar entries can worsen downstream selection even when discovery is correct.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Mixed listing | Epoch changes mid-read | Missing or repeated names | Wrong shortlist | Version comparison | Bound cursor | Restart listing |
| Competing versions | Incomplete retirement | Two active contracts | Ambiguous dispatch | Publication checks | Atomic switch | Correct release |
| Hidden metadata | Filter after pagination | Sparse pages or leaked titles | Information exposure | Role-specific tests | Filter first | Invalidate cache |
| Stale operation | Missed notification | Calls after withdrawal | Failed or disallowed work | Gateway denial logs | Live enforcement | Refresh client |

### Cost and Performance Implications

Suppose a platform has 800 descriptors but a desk can discover 45. With pages of 20 the client needs three calls. At an assumed 60 ms per sequential call the listing takes 180 ms before client processing. Listing all 800 first would require 40 pages and expose metadata unnecessarily.

At 2 KiB per visible descriptor the scoped view occupies about 90 KiB before framing. Reusing it across ten authorized requests can reduce network reads, provided the cache binding and expiry remain valid. Compare platform operation cost with the staff time and incident cost of manual updates.

### Security and Governance Implications

A descriptor is controlled configuration that may influence model behavior. Restrict publisher privileges, review ownership changes and retain previous versions. Omit credentials and internal connection strings from discovery. Recheck access at execution even when the selected operation appeared in a valid page seconds earlier.

### Production Readiness Checklist

- [ ] Validate uniqueness and lifecycle transitions before publication.
- [ ] Bind cursors to caller scope, grants, sort order and epoch.
- [ ] Compare one-page and multi-page results.
- [ ] Test retirement with a deliberately stale client.
- [ ] Recover after missed notifications and incomplete refreshes.
- [ ] Rehearse rollback without reviving a prohibited adapter.

### Architectural Verdict

Introduce a registry when independent capability releases justify its operational cost. Keep the publication path auditable and the listing path bounded. A versioned local manifest remains sufficient for a small co-deployed integration.

## 8. Related Patterns

A registry describes what is available. Other components decide what is relevant and what is allowed to execute.

### Complementary Patterns

[TOL-002 · Chapter 045](./045-tol-002-dynamic-tool-selection.md) ranks the visible operations. [TOL-001 · Chapter 044](./044-tol-001-typed-tool-invocation.md) binds a selected contract. [TOL-005 · Chapter 048](./048-tol-005-tool-execution-gateway.md) enforces live dispatch rules.

### Alternative Patterns

A static release manifest avoids a remote lookup. [PLT-002 · Chapter 139](./139-plt-002-agent-registry.md) catalogs agents with broader lifecycle and ownership obligations than individual operations.

### Conflicting Patterns

A shared catalog cache keyed only by server address can defeat [SEC-006 · Chapter 118](./118-sec-006-tenant-isolation.md). Bind visibility to authorization and prevent cross-scope continuation.

### Pattern Variants

A central catalog publishes one coherent release. A federated registry merges domain-owned descriptors under a common identity policy. A snapshot-based client can trade freshness for availability within a defined revocation envelope.

### Pattern Composition Example

An order team publishes a reviewed adapter version. The desk refreshes its catalog and selects the active operation. [TOL-004 · Chapter 047](./047-tol-004-tool-adapter.md) maps the stable business contract to the correct provider. The execution gateway checks that the version remains enabled.

### Further Reading

- Model Context Protocol, [Tools specification, 18 June 2025](https://modelcontextprotocol.io/specification/2025-06-18/server/tools), describes tool listing, capability declarations and change notifications.
- Anthropic, [Introducing advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use), illustrates on-demand discovery of tool definitions and its relationship to model context.

[Open the companion project](../../patterns/tol-003-tool-registry-and-discovery/README.md)

---

[← Previous](045-tol-002-dynamic-tool-selection.md) · [Contents](../../README.md) · [Next →](047-tol-004-tool-adapter.md)

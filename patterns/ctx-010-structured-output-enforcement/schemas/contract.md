Input is a trusted adapter envelope with finish and raw. Finish must be complete before parsing. Raw is the exact response text prior to object conversion. The ticket schema below documents the field constraints. This implementation also demands integer lexical form, rejects duplicate object keys and enforces a raw byte limit before parsing.

```json
{"type":"object","additionalProperties":false,"required":["version","queue","affected"],"properties":{"version":{"const":"t1"},"queue":{"enum":["delivery","access"]},"affected":{"type":"integer","minimum":1,"maximum":50}}}
```

Output has status and ticket. Only candidate carries a ticket. Invalid, incomplete, size, syntax, abstain and schema return null ticket. A candidate still requires business verification.

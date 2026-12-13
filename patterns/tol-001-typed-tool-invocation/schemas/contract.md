The fixture contains proposal and fault. Proposal is null or a parsed JSON object with exactly name and arguments. The only accepted name is orders.status.v1. Arguments must contain exactly order_id, a string O- followed by three ASCII digits. Fault is a simulation control outside the tool interface.

```json
{"type":"object","required":["order_id"],"additionalProperties":false,"properties":{"order_id":{"type":"string","pattern":"^O-[0-9]{3}$","minLength":5,"maxLength":5}}}
```

Output contains status, calls and state. Only ok returns a state from packed or shipped. Clarify, invalid and denied occur before dispatch. Unavailable and mismatch occur after one attempted read. The authenticated tenant and permitted orders come from trusted configuration.

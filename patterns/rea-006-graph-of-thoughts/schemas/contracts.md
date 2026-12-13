# Contracts


```json
{
  "packet":{"a":["impact","Late exports"],"b":["cause","Queue backlog"],"c":["recovery","Draining"]},
  "ops":[
    {"id":"L","parents":[],"refs":["a","b"]},
    {"id":"R","parents":[],"refs":["a","c"]},
    {"id":"M","parents":["L","R"],"refs":[]}
  ]
}
```

```json
{
  "nodes":{"L":["a","b"],"R":["a","c"],"M":["a","b","c"]},
  "groups":{"impact":{"Late exports":["a"]},"cause":{"Queue backlog":["b"]},"recovery":{"Draining":["c"]}},
  "missing":[],"conflicts":[],"omitted":[],"status":"ready"
}
```

The packet holds one to thirty records. The replay uses structured pairs as a stand-in for an approved extraction layer. A single terminal node is required. Unknown IDs fail the contract. A malformed graph raises a validation error. The calling service should quarantine the input and avoid retrying the same specification.

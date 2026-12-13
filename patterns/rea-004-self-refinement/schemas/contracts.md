# Contracts


```json
{
  "evidence":{
    "a":{"field":"impact","text":"Exports delayed"},
    "b":{"field":"owner","text":"Data operations"},
    "c":{"field":"next_update","text":"14:30 UTC"}
  },
  "replies":[{"impact":"a"},["owner","next_update"],
             {"impact":"a","owner":"b","next_update":"c"}]
}
```

```json
{
  "status":"ready",
  "refs":{"impact":"a","owner":"b","next_update":"c"},
  "trace":["draft","critic","editor"],
  "proposal":{"impact":"Exports delayed","owner":"Data operations","next_update":"14:30 UTC"}
}
```

Reject empty excerpt text and unknown tags at ingestion. A draft may be empty. Each selected value must be a string identifying an excerpt tagged for that field. A critique is a nonempty list of distinct missing keys. Reject duplicate object keys in a live JSON decoder before constructing dictionaries. The fixture reader assumes trusted, well-formed JSON files.

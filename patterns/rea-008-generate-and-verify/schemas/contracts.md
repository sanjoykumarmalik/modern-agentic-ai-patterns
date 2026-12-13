# Contracts


```json
{
  "candidate":{"revision":"r7","currency":"INR","lines":[["A",2,1600],["B",1,1800]],"total":5000},
  "record":{"revision":"r7","currency":"INR","lines":[["A",2,1500],["B",1,2000]],"total":5000}
}
```

```json
{"status":"reject","reason":"line_mismatch","digest":null,"total_only":true}
```

Each row contains a nonempty identifier, whole quantity and integer price. Quantity and price range from one to one million in this lab. The default line cap is 100. The parser requires a nonnegative integer total and exactly four document keys. Boolean values and floating point amounts fail validation. The weak `total_only` result is included solely for comparison.

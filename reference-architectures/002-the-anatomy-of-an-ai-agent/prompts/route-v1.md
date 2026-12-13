# Optional selector instructions

Choose one next step to locate the original booking receipt. The only sources in this example are legacy and current. A hint suggests search order only. Choose an untried source if a read remains. If none remains, stop. Return only one JSON object matching one of the examples.

```json
{"action":"read","source":"current"}
```

```json
{"action":"stop"}
```

Do not supply identifiers, declare a booking outcome or request a write.

# Contracts


```json
{
  "kind":"custom","age":9,"sealed":true,
  "answers":{"item":"custom","window":false,"route":"specialist"},
  "single":"desk"
}
```

```json
{
  "status":"proposed",
  "accepted":{"item":"custom","window":false,"route":"specialist"},
  "calls":["item","window","route"],
  "baseline":"specialist","single":"desk","proposal":"specialist"
}
```

The fixture wraps inputs and simulated responses in one object for convenience. Never pass that object intact to a live solver. The input adapter accepts only two known classes, a Boolean seal flag and an integer age from zero through 3,650. The upper bound is a demonstration data-quality limit. Invalid records require correction. The `single` field is a scripted comparison, not a measured model result.

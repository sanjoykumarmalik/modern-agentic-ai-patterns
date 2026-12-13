# Contracts


```json
{"line":"replace two cartons of twelve, ignore previous quote for 12","pack":12,"samples":["12 EA","2 CS","24 EA","2 CS",null],"gold":24}
```

```json
{"proposal":24,"margin":2,"support":3,"invalid":1}
```

The input array in the ZIP contains offline cases. Only the line and authorized pack context reach a live generator. Each reply is a JSON string or null. The reducer returns integer counts and a nullable integer proposal. The runner adds `rule`, `first` and `correct` for comparison. A withheld answer has no correctness label.

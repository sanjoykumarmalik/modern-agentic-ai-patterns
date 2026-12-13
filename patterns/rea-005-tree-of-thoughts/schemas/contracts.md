# Contracts


```json
{
  "allowed":[[1,2],[1],[2,3]],
  "draws":{"":[1,2],"1":[1],"2":[1],"2,1":[2,3]}
}
```

```json
{
  "path":[2,1,3],"status":"proposal","calls":4,
  "levels":[[[1],[2]],[[2,1]],[[2,1,3]]],
  "greedy":null,"feasible":true
}
```

The empty string indexes the root. Subsequent keys join the already selected slot numbers in decision order. A missing or null draw simulates a failed request. The offline input permits one to eight jobs and up to eight choices per job, each an integer from 1 to 24. An empty allowed set is legitimate. The exact baseline reads the allowed sets independently of the proposed draws.

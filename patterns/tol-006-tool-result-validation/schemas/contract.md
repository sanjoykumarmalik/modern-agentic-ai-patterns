The synthetic transport envelope contains ok and data. Only Boolean true permits inspection of data. A success object requires tenant, account, request, observed and state. Observed is an integer timestamp in the same synthetic clock as now. State is open or paused. The authenticated invocation binding supplies the expected tenant, account, request, current time and maximum age.

Output contains status and record. Only verified exports state and observed. Invalid, upstream, schema, scope, correlation, future and stale export null. An age exactly equal to the configured maximum is allowed.

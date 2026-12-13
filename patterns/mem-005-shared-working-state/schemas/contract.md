One replay contains one to eight update attempts for one bound case. Each event is a triple of authenticated role, expected revision and checked result. Identity owns the identity field. Address owns the address field. Results are pass or fail. Revision starts at zero.

The output contains a status per attempted write, final revision, both fields and ready. Null means unrecorded. Only two pass results produce ready. Each role can fill its own field once. Later changes need a separate correction process.

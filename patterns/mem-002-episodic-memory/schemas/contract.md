Each case contains symptom, build and episodes. Symptom is delayed or duplicate. Build is a positive integer major release. Each historical record has a unique id, tenant, symptom, build, day, reviewed flag, outcome and action. Outcome is resolved, failed or unknown. Action is check_lag or compare_keys.

Output contains status and episode. Only recalled contains a projection with id, day, symptom, build, action and outcome. Other statuses are invalid, none or conflict. Times are synthetic days. The scope is a single service and support purpose.

A replay is a list of at most 30 profile events. Each event contains tenant, subject, purpose, revision, effective day, until day, source, approved and value. Value is email, phone or withdraw. Revisions are positive integers. Effective is inclusive and until exclusive. A withdrawal has no end date. Only a profile source can establish a confirmed preference.

Output status is found, missing, invalid, conflict, withdrawn or expired. Only found exports a channel and its revision. All other outcomes export null in both fields. The trusted service fixes tenant, subject, purpose and current day.

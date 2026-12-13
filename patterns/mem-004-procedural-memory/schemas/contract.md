Input is a trusted replay object with tenant, method, epoch, verified and receipts. The verified Boolean simulates an integrity service decision. Receipts are an ordered prefix of successful checks for the same case and method version. The caller cannot write these fields directly.

The result contains status and next. Only guide exports a procedure and a step. Complete has no next step. Denied, stale, unverified, invalid and conflict release nothing. No instruction executes in the lab.

A replay is an array of one to twenty turns. A turn is a six-element array containing integer time, tenant, principal, session, operation and argument. The first four values simulate trusted runtime context. Supported operations are select with one authorized order, use with null, and clear with null. The service has fixed order grants for this fixture.

Each result is a pair of status and reference. Only resolved includes the order identifier. Remembered, cleared, clarify, denied and invalid return null. A selection expires at selection time plus ttl. Reads do not prolong it.

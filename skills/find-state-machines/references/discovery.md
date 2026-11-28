# Discovery prompts

Use the categories that exist in the app. Add domain terms found in schemas, routes, and tests. Neither this list nor any search result establishes completeness.

## Two complementary passes

1. **Structure to behavior:** map shipped entrypoints and owned data, search candidate state holders, then follow their writers and consumers.
2. **Behavior to structure:** walk each feature's main journey and failure/recovery paths. Trace what the app must remember between events, including state encoded by record existence, timestamps, queued messages, subscriptions, or object identity.

Reconcile both passes against the coverage map. An area with no keyword hits still needs a lifecycle trace before it is marked inspected.

## Where state hides

| Surface | Leads to follow |
| --- | --- |
| UI and navigation | Open/closed, selected item, wizard steps, permissions, mounted/unmounted, disabled controls, route/query parameters, dialogs that outlive a request. |
| Requests and forms | Loading/error/data triples, dirty/valid/submitting/saved flags, optimistic updates, pending promises, abort controllers, request IDs, debounced saves, stale closures. |
| Domain records | Status strings, nullable foreign keys, active/deleted rows, started/completed/cancelled timestamps, separate “pending” tables, revision counters, soft deletion, expiration. |
| Background work | Queue visibility, leases, retry counts, delayed jobs, partial progress, dead letters, cancellation, scheduled cleanup, crash recovery. |
| Authentication and connections | Signed out/challenged/authenticated/expired, token refresh, reconnect/backoff, subscriptions, resource acquisition/disposal. Inspect control flow without collecting secrets. |
| External workflows | Webhooks, provider statuses, fulfillment, billing, uploads, moderation; boundary contracts and local reconciliation, not guessed remote implementation. |
| Persistence and synchronization | Hydration, migrations, local cache/server authority, offline edits, multiple tabs/devices, conflict resolution, replay, duplicate events. |

With ripgrep available, adapt these examples to real source roots and languages; use equivalent tools otherwise:

```sh
rg --files src app server jobs db tests
rg -n -i 'status|phase|stage|pending|loading|retry|cancel|abort|timeout|expire|complete' src app server jobs
rg -n 'useState|useReducer|useEffect|subscribe|dispatch|emit|setTimeout|setInterval' src app
```

Run only against roots that exist. Exclude dependencies/build outputs according to project layout. Also inspect schema defaults/checks, database triggers, event registrations, cleanup hooks, and entrypoints not represented by those names. Avoid full logs, environment files, and secret-bearing data when control flow is sufficient.

## Trace both directions

For a candidate field or predicate:

- Find initialization, all assignments/setters, mutations behind helpers, deserialization and recovery, not just rendering reads.
- Follow inbound actions from UI, APIs, workers, webhooks, timers, and migrations. Find where guards actually run.
- Follow outbound effects and acknowledgments. Identify when a transition becomes durable versus when a side effect occurs.
- Follow readers that decide what can happen next; identify duplicate representations that can disagree.
- Read related tests as evidence of intent and behavior, not proof that untested paths are safe.

Useful questions: Can cancellation be followed by success? Can a retry repeat a side effect? Can a newer request finish before an older one? Does reset invalidate pending work? What survives a restart? Who resolves conflicting writers? Which events are legal in terminal states? What exits an intermediate state if the expected callback never arrives?

Check these only where the architecture makes them plausible. For instance, a synchronous local toggle does not need a distributed-consensus analysis.

## Model boundaries honestly

A document's edit state and its network request state may be separate regions: a saved document can be edited while its prior save is still pending. Report their coupling instead of flattening both into one `status` enum. Conversely, `isLoading`, `error`, and `data` may be three projections of one request lifecycle rather than three machines.

The set of representable flag combinations is not the set of reachable states. Prove a path from initialization or recovery before calling a combination reachable. Restored data, external writers, and concurrency can create paths that a single-thread happy-path trace misses. Label guards or histories that cannot be inspected as unknown.

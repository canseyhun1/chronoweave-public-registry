# ChronoWeave Public Timeline Protocol · 0.1

## Temporal fields
- `historical_position`: claimed position on the shared timeline. It is a declaration unless backed by evidence that supports the specific claim.
- `recorded_at_utc`: actual time the record was created in the registry. Never overwrite it to mimic an earlier creation time.
- `anchor`: optional reference to a historical artifact or event. A reference is not proof until independently verified.
- `evidence_status`: explicit state of the attached evidence.
- `previous_record_hash`: hash of the prior sequence record, or the genesis constant for the first record.
- `record_hash`: SHA-256 of the UTF-8 bytes of the JSON object excluding `record_hash`, serialized with compact JSON separators while preserving field order.

## Snapshot rule
Every published registry file is a snapshot. Once published, keep it as an immutable versioned file. Later records create a new snapshot. Do not silently rewrite old published entries. Use correction or supersession records.

## What publication means
A publicly hosted snapshot means anyone with the URL can retrieve the same data file. It does not mean that all internet platforms recognize it, that independent nodes have reached consensus, or that declared historical positions are historical facts.

## Roadmap to stronger public status
1. Publish the exact snapshot from at least one public static host.
2. Timestamp the exact `registry.json` bytes using OpenTimestamps.
3. Publish a second independent mirror.
4. Add signed submissions and independently operated validators.
5. Define governance for acceptance, correction, conflict resolution, and deprecation.
6. Only after those steps, evaluate a consensus layer.

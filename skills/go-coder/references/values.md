# Zero values, invariants & input decoding

Can the caller build it without you? Try `var q Quota`. Private fields rule out an arbitrary field assignment from another package, yet leave the [zero value](https://go.dev/ref/spec#The_zero_value) available. Named integer types also admit conversions. A constructor alone proves little about the value at a protected operation.

Make the zero value either useful (an empty `bytes.Buffer`) or **fail-closed** (a zero grant admits nothing).

[Inclusive quota with a closed zero value](values-example.md)

If omission must be reported separately, preserve presence until the boundary can return that error (**tri-state PATCH**: omitted vs explicit `null` vs value). If zero means unlimited in a published format, changing it to refusal breaks clients. Resolve the wire meaning once before admitting work.

## Checked values, overflow & decoding

Use names at the call site for swappable roles, such as source and destination accounts. A small struct can make related settings legible. Keep ordinary pairs such as `value, ok` and stored booleans. Split a mode argument into operations when callers would otherwise need to look up what `true` does.

Validate relations together. Guard **integer overflow**, sign and signed-unsigned narrowing before conversion, multiplication, slice indexing or allocation. For a bounded unsigned total, establish `used <= limit` before checking `cost <= limit-used`. Carry that checked amount into the debit. Protect the check and update together if another writer can intervene.

Decode into fresh temporary state when a failed decode must preserve the previous value. Bound bytes and elements while reading. Apply the same rule to restored data. Distinguish omission, `null`, empty and malformed input where the contract does. Take a **defensive copy** of mutable slices or maps that can change underneath a validated decision.

Keep one state per key when outcomes exclude one another. A named constant set leaves other numbers representable. Handle unknown input explicitly and test every owned transition. Sort keys only when order is promised. A map's iteration order supplies no wire guarantee.

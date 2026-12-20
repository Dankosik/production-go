# Zero values, invariants & input decoding

## Domain representation

Start with ordinary Go values. If callers have to line up parallel collections, reconcile flags or remember which fields are meaningful together, represent that relationship once where it is decided. A small struct can carry a checked decision through to its effect. Keep a slice, map or simple result pair when it already expresses the rule directly.

## Zero values & construction

Private fields stop direct field mutation from other packages, yet callers can still construct the [zero value](https://go.dev/ref/spec#The_zero_value) (`var q Quota`) or convert into named integer types. Enforce invariants at the operation, not only in constructors:

- Make every exported type's zero value either **immediately usable** (`bytes.Buffer`) or **fail-closed** (a zero grant denies admission).
- Preserve published wire meanings: if `0` already means unlimited for existing clients, changing it to refusal breaks compatibility. Resolve wire meaning once at the ingress boundary.
- For **tri-state PATCH** inputs where omission differs from explicit `null` and a value, preserve presence explicitly until validation completes—a plain pointer conflates omitted with `null`.

## Checked values, overflow & decoding

- **Prevent argument swaps** on same-type roles (such as source and destination accounts) with named struct fields or distinct types; keep ordinary pairs (`value, ok`) simple. Split boolean mode flags into separate operations when callers must look up what `true` means.
- **Validate arithmetic before converting or allocating.** Check sign and narrowing bounds before integer conversion, multiplication, or slice indexing. For bounded unsigned totals, establish `used <= limit` before checking `cost <= limit-used`, then carry the checked amount into the debit under the same owner.
- **Keep failed decodes side-effect-free.** Decode into fresh temporary state when failure must preserve prior state. Bound input bytes and element counts while reading, and apply the same validation rules to restored/persisted state.
- **Retained decisions & exhaustive states.** Protect stored decisions from [later caller mutations](lifetime.md). Keep one state per key when states are mutually exclusive, handle unknown enum/integer values explicitly (named constants do not restrict underlying values), and sort keys whenever deterministic wire order is promised.

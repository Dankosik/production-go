# Allocation, GC retention & lock contention

Which work can disappear?

**Allocation samples point to parsing.** Bound input first. Inspect a token before copying it. Keep a snapshot only for retained values. A tiny slice of a huge input may justify a copy (`bytes.Clone`/`strings.Clone`) to release its **backing array**; a 3-index capacity limit alone will not release it. Measure retained heap (`inuse_space`) after the owning operation ends.

**GC retains discarded elements.** Check pointers beyond the shortened length. Use the slice returned by the operation. Since Go 1.22 several [slices operations](https://go.dev/blog/generic-slice-functions) clear their discarded tail. Clearing shared storage can change what another view observes.

**Profiles point to contention.** Move decoding outside the lock, then revalidate the generation before publication. Count extra duplicate work and watch the tail under hot-key skew. A map snapshot shifts cost to writers. Pooling large buffers with `sync.Pool` may raise steady memory and complicate ownership.

**Writes dominate.** Buffer only where visibility can wait. Check Flush at the promised boundary, including final bytes. Compare failed writes, partial output and disconnect latency. Flush to an underlying writer alone gives no durability guarantee.

**Binary size or startup dominates.** Measure instantiations, initialization and dependency changes in the shipped configuration. Consider a concrete inner operation only when the duplicated work justifies a second entry point. Compare build time, binary size and warm throughput before retaining the extra layer.

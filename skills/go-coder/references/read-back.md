# Audit Step 2 · Read the change as the next maintainer

Stay in the same session after Step 1 is green. Hold behavior fixed. Read from the client through each effect. A reader starting at the error may never see which earlier write took effect. Can they recover that fact where they decide what to retry? Could removing a layer make ownership or failure order clearer without spreading a decision? Do names, ordinary checks and exported documentation already make the result plain?

Keep partial progress, conditional work, error identities, individual writes, deadlines, bounds, redaction, alias lifetimes and cleanup order intact. Remove only machinery that obscures them. Keep sound code. Recheck affected behavior, formatting and lint after edits. Report what changed or why nothing needed changing. Route a suspected behavior defect back to the owner separately.

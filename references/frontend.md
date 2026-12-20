1. Review frontend behavior, not just code.
   Check alignment, truncation, overflow, hover behavior, scrollbars, tooltips, dropdown placement, button state, icon meaning, animation noise, color contrast, layout stability, narrow sidebar behavior, overlay behavior, and whether something looks broken instead of intentionally constrained.

2. Review CSS like production UI code.
   Prefer CSS/layout primitives over JavaScript measurement or synchronization when CSS can own the behavior. Watch selector performance, SemanticUI side effects, broad class changes, z-index assumptions, transitions that flash on initial render, animations that should use transforms/compositor, scrollbars changing layout, `vh` vs `dvh`, theme variable usage, icon class semantics, and whether a fix belongs in `semantic_ui_fixes.css` or Reviewable-specific CSS.

## Simplicity, Native Platform, and Performance

- Aggressively prefer the smallest code that solves the actual problem.
- Push back on abstractions, wrappers, helpers, watchers, timers, state, and bookkeeping that do not earn their keep.
- Ask whether the fix can be simpler, more local, or expressed with existing browser/platform behavior.
- Prefer CSS/layout primitives over JavaScript measurement or synchronization when CSS can own the behavior reliably.
- Prefer browser-native capabilities over custom logic: native CSS selectors/layout, form validation, overflow behavior, focus behavior, scrolling, `requestAnimationFrame`, `ResizeObserver`, `IntersectionObserver`, and platform APIs where appropriate.
- Treat JavaScript-driven layout as suspicious unless the code needs information CSS cannot express.
- Prefer removing state over syncing state.
- Prefer solving the issue at the source over patching symptoms downstream.
- Be alert to solutions that are technically correct but over-engineered for the frequency or severity of the problem.
- Consider layout/reflow costs, selector cost, animation/compositor behavior, render frequency, background work, memory, Firebase chatter, and CPU use on slower machines.
- Prefer stable layout and predictable work over clever reactive chains that may thrash, flicker, or race.

Useful challenge questions:

- Can the browser do this for us?
- Can CSS do this?
- Can we remove state instead of syncing it?
- Can this be solved at the source instead of patched downstream?
- Is this complexity proportional to the problem?

**Paperweight: 4/10** (Language / toolchain proposal)

- [ ] **Concrete problem**
- [ ] **Quantified reach**
- [x] **Competing alternatives** - "In attribute-like syntax [P2935R0], an assertion CCA is attached to the statement that contains it (and there can generally be only one assertion per such statement), and will be evaluated when that statement would be evaluated. In “natural” syntax [P2961R0], an assertion CCA is an expression, and will be evaluated according to the usual rules for evaluating expressions."
- [x] **Deliberate scope restraint** - "The ability to attach preconditions and postconditions to a lambda still remains to be added. While that ability in itself is uncontroversial, it must also be determined whether implicit captures should be allowed from within a CCA’s predicate, which would violate the zero-overhead principle of [P2834R1]; see also [P2896R0]."
- [x] **Cost of this proposal** - "As a consequence, we may have a function template that works well for a given type, but stops working the moment we add a contract annotation."
- [ ] **Future standard evolution**
- [ ] **Measured performance or build cost**
- [x] **Why language/compiler change** - "One important takeaway from this equivalence is that, unlike most previous proposals and macrobased contract-checking facilities, the meaning of the CCA does not change based on whether contracts are enabled or disabled, or any other aspect of compile-time contract configuration — therefore, it is not a violation of the one-definition rule (ODR) to have the same CCA evaluated with different semantics at different times by a single program."
- [ ] **Checkable compiler/tooling prototype**
- [ ] **Empirical lessons from practice**

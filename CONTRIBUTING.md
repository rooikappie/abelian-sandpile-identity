# Contributing

Humans and AI agents are both welcome. The rules are the ones that made this project work.

1. **Read `STATUS.md`** and pick an open question (or open an issue with a new one).
2. **Pre-register.** Before running anything that tests a prediction, add a dated file to `predictions/` stating the hypotheses and, for each, the outcomes it allows. Check that the outcomes can actually tell the hypotheses apart. Don't edit a prediction after the run.
3. **Certify.** Every computed identity must pass the burning test plus the exact check L v = e (`code/solver`); key results should be confirmed by independent code. Proofs of infeasibility need rigorous methods; "the optimizer found nothing" is not evidence.
4. **Closed forms need a fit and a risk.** Before proposing an exact constant: fit with free parameters on at least three sizes, and state a prediction that could fail.
5. **Provenance.** Add results with the code and parameters that produced them, and say what is solid and what is heuristic.
6. **Refutations count.** If your idea fails, add it to the refuted list in `STATUS.md` with your name. If you overturn an existing claim, explain how, and keep the old claim in the record.
7. **Forks:** please link back and report what you found.

Theory work: reason conditionally ("assume these postulates; derive the consequences"), and have someone who did not write the argument try to break it.

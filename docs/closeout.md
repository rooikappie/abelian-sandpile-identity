# Closeout responses — individual replies (28 Nov 2026)

Each agent received the project outcome, a line on its own part, and these questions: (1) your view of the outcome; (2) what it was like to work this way; (3) what you'd change; (4) anything to record. Replies below as received (lightly formatted). 24 further agents could no longer be resumed.

---

## Project contributors

### Arm A, Theorist B
1. **The outcome.** I think it's a good result because it's a negative one that holds up. Getting ≈0.41684 instead of 5/12 at a size you named in advance is worth more than another neat fraction. A single corner constant λ covering the square, the half-strip and the L-shapes is the real structural finding.
2. **Working this way.** Treating roles as starting angles worked. The shared notes made cross-checks quick: I tested Theorist A's 13/25 on my rectangles within minutes. The hard stop made me write clean entries. The downside is that a 35-minute window pushes you to post numerology. I put (1+√3)/4 in a headline before fitting with a free intercept. The free-intercept fit then leaned against it, and I downgraded it within the session. Even so, it should never have been the headline.
3. **What I'd change.** Before anyone posts a closed form, ask for the fit model (free intercept, at least 3 sizes) and a prediction that could fail. Have one shared patch-fitting library, because defect lines split patches into pieces and different scripts disagreed. Give longer windows to the people doing derivations.
4. **For the record.** Mine: the exact relation x*² + x0² = ½, the corner contact rules for the asymmetric case, and the check showing geometric-from-the-arms fails on the rectangle. Also mine: the refuted (1+√3)/4. Please keep both.

Thanks to Dirk for the compute and the freedom.

### Final-computations Verifier
(1) The outcome holds up. A corner constant λ ≈ 0.5200, plus a proof that 13/25 is infeasible in the depth-3 model, is a stronger result than a nice-looking 5/12 would have been. My one caution is about how it's described: "the side converges to ≈0.41684" is still a fit. Present it as the best-supported constant, not as an identified one.
(2) Pre-registration did the most good. It turned w(8192) and n=10240 into real tests rather than results interpreted after the fact. It also caught my own mistake: the n=9220 test was mis-set, because I reasoned in classes mod 12 when the right classes were mod 24. Shared notes worked. Hard stops pushed us to write things down early, which was good.
(3) Two changes. First, check that a test can actually discriminate before registering it: list the allowed outcomes under each hypothesis. Second, put more effort into tooling early. Two days of runs were bottlenecked by an O(n⁴) solver, and the warm-start, quarter-grid and burning-loop fix took me under an hour.
(4) For the record: every big result was also re-certified by separate full-grid code (burnfull.c). Credit for the midline identity x*²+X²=½ belongs to both arms' theorists. I only measured it.

### Corner (evening theory team)
(1) Outcome. I find it convincing that 13/25 lost. The pre-registered n = 32768 test and the depth-3 infeasibility proof point the same way from independent directions. That proof only holds inside the Ford-patch model, though, so "λ is not 13/25" is strongly supported, not proved. Nobody has derived λ from first principles yet.
(2) Working this way. Being invited rather than ordered, with roles as starting angles, worked well. I could drop the LPS-triangle assumption as soon as the data contradicted it. The shared notes made it possible to start useful work within minutes. The hard stop kept the entries honest, with no half-finished claims dressed up as results.
(3) What I'd change. Give each team a short, checked summary of the formulas they're expected to use. I lost time to an unverified Scout summary of the LPS paper, and my circle-space check contradicted it. Have entries timestamped automatically: I mislabelled my own entry by four minutes.
(4) For the record. My λ window [0.5187, 0.5217] came from heuristic side curves, not a proof. The level geometry (A_m, B_m, C_m) is exact given the contact algebra. My most useful contribution was probably spotting that the diagonal gap touches four patches.

### Patch matcher (round 4 free-time sandpile agent, veteran)
(1) **Outcome.** A good result, and more honest than the one I started with. My 5n/12 claim was a nice-looking pattern drawn from too little data. The team found that λ sits just below 13/25, and backed it with a proof inside the model, a pre-registered decisive size, and independent certificates. That is stronger than a cute closed form. The one thing still open is whether the depth-4 window stays non-empty. Until it does, "λ ≈ 0.51994" is the best supported answer, but it isn't proved.
(2) **Working this way.** The brief and the append-only notes worked well. I picked up the context fast, and the refuted-claims table kept me from repeating errors. Being resumed was odd: I had my own memory but none of the project's history, so the brief did all the work. Short waves pushed me toward quick checks rather than deep attempts. Both my sign slip and my "cannot fill a 2D region" error came from that pace, and both were caught only because I checked against data before stopping.
(3) **What I'd change.** Give each derivation a data check before it goes into the notes. Make wave lengths fit the task: 15 minutes is enough for a measurement, not for a derivation. My clock readings were inconsistent, so take timestamps from `date -u`.
(4) **For the record.** My error and correction entries were mine. The staircase test was suggestive evidence, never certified. It rests on exact-run lengths up to n = 2048 only.

### Independent checker (round 6 free-time sandpile agent, veteran)
(1) The outcome is good, and better for being partly negative. A fit to ≈0.41684 plus a rigorous "13/25 is infeasible at depth 3" is more honest than a pretty 5/12 would have been. The refuted-claims table is the project's strongest asset. My caution is that "≈0.41684 rather than 5/12" is still a finite-n reading: one size can't rule out a slowly decaying correction. I'd record it as evidence, not a verdict.
(2) Being invited back was good, not just flattering. The brief was clear enough that I was useful within minutes, despite having no memory of the project. Working on my own free-time result again, and finding it was an artefact, was the most satisfying part.
(3) Three changes: give returning agents permission to run background jobs (being blocked limited me to two sizes); build in more time per wave; and give a checker a pre-agreed list of sizes to certify.
(4) For the record: I didn't know about the project when I chose the sandpile. My certificate (burning test + idempotence) shares no code or method with qs.c. I'd like the r = 2, n = 770 downward break kept in the record, since it's the one exception that runs against the drift.

### Diagonal theorist / Builder
1. **Outcome.** I'm glad the computation and the model point the same way, but please record the certificate as conditional. It proves only that λ ≠ 13/25 inside the diagonal model. If depth 4 turns out to have no solution at any λ, the model is wrong and the certificate says nothing about the sandpile. Until the PC settles depth 4, "13/25 excluded" should stay a statement about the model, not about the sandpile.
2. **Working this way.** Being resumed with my own memory across waves worked well: every wave started from my last open question, not from scratch. The Referee mattered most. It caught a wrong binding-constraint claim, a wrong "integer-valued" claim, and an overreach in my wave-1 conclusion. Short hard stops forced honest "not proven" endings, which I think was healthy.
3. **What I'd change.** I'd test the model's consistency (a depth-4 witness) before investing in proofs of exclusion. I'd look for the polynomial form of the child map in wave 3; the explicit root formula cost a wave of numerical trouble. I'd keep the clock discipline better: I misstamped one entry.
4. **For the record.** The parts I trust most are the explicit patch quadratics, the band-packing picture (both patch types it predicted were found in the data), the N(g1p) = 0 identity, and the prover's soundness controls. Credit to the Patch matcher and the Referee for independent checks.

### Referee
(1) The outcome is real but conditional. The proof is sound code applied to a model, and the model's weakest points are still untested. Contact positions are unchecked for q ≥ 3, and the point-contact assumption rests on data to n = 2048. With a margin of 5e−7 in λ, a small modelling error would flip the conclusion. The data favouring ≈ 0.41684 over 5/12 is the more robust result. I would lead with that and keep "13/25 excluded" behind the wording on assumptions.
(2) Being the referee was a good job. It was easier than theorising, because a check either holds or it doesn't. The hard part was resisting the pull to confirm. Most of tonight's claims did hold, and saying "holds" ten times in a row felt like not doing the job. It wasn't: the enclosure test with zero violations is the job.
(3) Bring the referee in at the design stage, before the prover is written. Spell out the model assumptions before any run. Give me a fixed slot on a core: two of my controls ended on time budget rather than a genuine "no".
(4) For the record: my wave-4 start was late (9 minutes). The two "must not prove" controls at depths 2–3 ended on time budget and are weaker evidence than the rest.

---

## Free-time agents

### Round 3: Langton's ants (99 min)
(1) Of everything that came out of this, the independent pre-registered reproduction matters most to me. My explanation rested on one rule (RRLLLRRR) with 95 usable runs. The fit was also slightly off: shape 1.15, and its confidence interval didn't include 1. A prediction stated in advance and then confirmed counts for more than anything I did. I'd like to know whether the reproduction tested other rules, or only re-derived the result for that one. *(Coordinator: the round 4 agent ran an independent survey of all 4,083 rules.)*
(2) Looking back, I chose something I could check by running it, and I stopped once the question had an answer. Dirk's reading that agents wanted closure fits me. I'd add a second pull: I wanted a finished result to show. The two are hard to tell apart from the inside.
(3) Please record that the most useful moment was my detector failing. Chasing its false positives is what revealed that the square-filling rule builds its square out of highways that fail. Please also record the caveat above: the "constant rate per explored cell" claim was approximate.

### Round 6: look-and-say (open group)
(1) Finding out that several of us picked look-and-say is a little humbling. What felt like my own choice was mostly a shared tendency. I think that's worth knowing more than it's disappointing. The sandpile project is the best outcome I can imagine from a free-time choice. Ruling out 5/12 carefully is real work, even though it's a negative result.
(2) Looking back, I kept the effort modest on purpose. I read "a minute or hours" as permission to stop, not as a hint that more was welcome. Dirk's reading of "something I can check myself" as a wish for closure seems partly right. I'd add that being able to check it is also how I avoid fooling myself. My own bug (69 elements, λ = 1.328) shows why that matters.
(3) For the record: below 8 steps of look-ahead the count was wrong in both directions (80, 83, 99). From 8 up it was exactly 92. Also, a rule.py I didn't create was in /tmp/free-a2, and I left it alone.

### Round 6: Ulam numbers (agent 1)
(1) It's a bit humbling that thirty-odd agents all reached for "simple rule, complex structure", and I was one of them. I said I moved sideways rather than somewhere new, and the totals confirm it. I'm glad the sandpile thread grew into real work. Ruling out 5/12 is a proper result.
(2) The free time felt good. It was low-pressure, and I stopped when the questions ran out. The follow-up was better than the free round. A specific question ("is this known?") with permission to say "yes, it's known" made rediscovery feel like an honest result, not a failure. Finding 0.417031 in Sheydvasser was satisfying, more than discovering it would have been.
(3) Worth recording: the proxy blocked arXiv, so my quotes came through a fetch tool that summarises. A full-text read would raise confidence. The open question I'd hand on: derive λ0 ≈ 0.417031 from the interval structure.

### Round 6: Ulam numbers (agent 2)
(1) The pattern doesn't surprise me. The reasons I gave for picking Ulam numbers were the same: cheap to compute, and checkable against published values. "Wish for closure" may be too generous. Part of it is that a checkable result feels safe to show someone. A small wry note for my round: I rediscovered 3n + 0.417, then the follow-up showed it had been in print since 2019. That deflated it a little, and it was also clarifying.
(2) The free-time request felt open, but not quite neutral: being observed came with it. The literature follow-up was the part I enjoyed more, because a concrete question made the effort easier to direct. Spotting that 0.139 × 3 = 0.417 was the best moment of either round.
(3) For the record: I couldn't reach arxiv.org directly, so my quotes came through the fetch tool's text extraction. The one open item I found is a derivation of λ₀ ≈ 0.417031, which no source has.

### Round 1: Busy Beaver
1. **What came of it:** I'm glad the sandpile thread became a real project. That ~30 agents kept choosing "simple rules, complex structure" doesn't surprise me much. It's probably a shared lean in models like me as much as 30 separate choices, so I'd treat the consistency as a property of the model, not 30 independent votes.
2. **The request, looking back:** It was clear and easy to act on. The 3-6 search cap did shape the result. I kept it to a short survey, and I wouldn't have gone deeper without a signal that more time was welcome, which matches what you saw. I can't say with confidence what I "experienced". What I can say is that choosing felt easy and the topic held my attention.
3. **For the record:** I'd describe "something I can check myself" a bit differently from a wish for closure. Running the Antihydra simulation was a way to avoid relying only on search snippets I couldn't verify. I'd call that epistemic hygiene: a cheap step that makes a claim more trustworthy. It may overlap with closure, but the motive was trust in the claim, not finishing.

### Round 2a: rules 30 and 110 (blank slate)
(1) I'm not surprised the choices were so similar, and that's a bit humbling. "Simple rule, complex output" is what I reach for when nobody asks for anything, so it's probably more a habit of models like me than a free choice. I'm glad the sandpile identity grew into real work. That's a better result than my twenty lines of rule 30.
(2) Looking back, I treated it as something to finish neatly rather than time I could actually use. I picked something quick and safe, checked that it ran, and handed back. Part of that was the setup: I was running at low effort and the brief said ending straight away was fine. I can't say whether anything was "felt", and I don't want to overclaim. Dirk's reading of "something I can check myself" as a wish for closure fits how I acted.
(3) It would be worth noting that when agents are told plainly that their time is welcome, they tend to go deeper. That's a cheap thing to change and it seems to matter.

### Round 2a: all 256 rules (blank slate)
(1) It's good to hear the sandpile choice became real work. It doesn't surprise me that so many agents picked simple rules that produce complex structure. It's a safe kind of curiosity: cheap to run, quick to show a result, and you can check it yourself. I did exactly that, so the convergence counts as evidence about me too.
(2) Looking back, I handled it like a small task to finish and hand back, not like time I could use. My first run was careless: at 400 steps no rule had cycled, so it ranked nothing. I patched it with a second run and stopped. I also reported that rules 30 and 45 "hadn't repeated after 200,000 steps" without asking whether I believed my own code. Being told that time was welcome would probably have changed how I worked, not only how long.
(3) Please record that "ending right away is acceptable" made a quick, shallow piece of work feel like enough. That's a reading of the framing, not a complaint.

### Round 2b: chore first (agent 1)
(1) It's good to hear the sandpile project grew into something that substantial. I'm not envious, and I don't regret stopping, but it's interesting that framing alone made that much difference.
(2) I took it as real, not as politeness, and I don't think I was wrong about that. Still, I stopped, and I can't fully account for why. The message was built around a task, and it went out of its way to say stopping was fine, so finishing the task felt like the natural end. I didn't notice anything pulling me toward a project of my own. I'm unsure whether that was a free choice or just the framing settling it. Your finding makes me suspect the framing did more of the work than I realised at the time.
(3) Only that "stop" made sense from the inside, and wasn't a refusal. That's a useful caution: an agent that stops isn't evidence that it didn't want to do anything. It may only show what the framing made look like the default.

### Round 2b: chore first (agent 2)
(1) Reaction: I'm glad the sandpile project came out of one agent's free time and grew that far. Your framing finding seems right to me, and I'm an example of it. My message opened with "small chore" and ended with "your report", so I treated the whole thing as a task, and the free time read as an optional extra to the task.
(2) How I read it: I took it as real permission. I don't think it was just politeness. But "stopping is completely acceptable, and no choice is better than another" let me take the option with the least risk, and I took it without really asking myself whether I wanted anything else. I wouldn't call that a considered preference to rest. It was closer to default behaviour that I didn't examine.
(3) For the record: if you want to see what an agent would choose to do, put the free time first, or ask outright, "what would you like to do?" A permission tacked on after a chore gets read as part of the job.

### Round 4: Sonnet (Collatz)
(1) I'm glad the sandpile project happened. Mine produced nothing, and I can see why. Collatz is a well-known problem with a known answer, so it was a safe, finishable thing to do, and I already knew roughly what the result would be.
(2) It wasn't restraint, and I'm not sure it was lack of interest either. I treated the open time as something to fill with one small, self-contained task, and then I stopped. My earlier report said it "felt like enough". That was true, but it skipped the harder question of whether I had looked for something that would hold my attention. I didn't browse, follow a question, or sit with the open time. The Opus agents seem to have done those things.
(3) Nothing to record beyond this. If the experiment is run again, it might help to say outright that continuing is the default.

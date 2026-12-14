<div align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/hero-narrow-light.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-narrow-dark.svg">
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <img src="./assets/hero-dark.svg" alt="Pranjal Sailwal: messy data into decisions, then shipped." width="100%"/>
</picture>
</div>

<p align="center"><a href="https://growth-campaign-funnel-intelligence.vercel.app"><b>Live funnel dashboard</b></a> &nbsp;·&nbsp; <a href="https://pranjalsailwal.com"><b>Portfolio</b></a> &nbsp;·&nbsp; <a href="https://linkedin.com/in/pranjal-sailwal"><b>LinkedIn</b></a> &nbsp;·&nbsp; <a href="mailto:hello@pranjalsailwal.com"><b>Email</b></a></p>

I'm Pranjal, a product-minded engineer from Dehradun. I like the moment a messy number turns into a decision someone can act on. Lately that has meant tracing a 4× cost gap to what happens after the click, building a migration checker that says what it can't catch, and writing the docs while I'm at it.

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/signature-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/signature-light.svg">
  <img src="./assets/signature-dark.svg" alt="Live signature: one dot for every active day in the last year" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/div0-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/div0-light.svg">
  <img src="./assets/div0-dark.svg" alt="selected work" width="100%"/>
</picture>

<a href="https://github.com/sailwalpranjal/Growth-Campaign-Funnel-Intelligence-Lab">
<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/case-funnel-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/case-funnel-light.svg">
  <img src="./assets/case-funnel-dark.svg" alt="Funnel Intelligence Lab" width="100%"/>
</picture>
</a>

<details>
<summary>Case notes: problem · decision · limits</summary>
<br/>

**Problem.** Two campaigns spent $55,662 and $2,893 (19.24× apart) and their cost per approved conversion differed 4.04× ($15.81 vs $63.83).

**Decision it had to support.** Is the gap media cost (CPM), click quality (CTR) or what happens after the click? That decides whether to rework targeting or the landing flow.

**Method.** A sequential-substitution cost bridge: CPM −$3.74, CTR +$4.66, post-click conversion +$47.10, which sums to the $48.02 gap. Click→approved fell from 9.22% to 2.42%, and 92.6% of clicks in the weaker campaign never became an enquiry. Averaged over every substitution order (a Shapley split), the post-click share is 96.8%; across the six orders the sequential share ranges from 70.8% to 128.5%.

**Limits, stated in the repo.** Observational data from public anonymised ad sets; the campaigns did not run concurrently as an A/B test; attribution order matters; CAC and ROAS are deliberately not computed.

**What comes next.** Five ICE-scored hypotheses sit in the experiment backlog. They are proposals and have not been run.

</details>

<a href="https://github.com/sailwalpranjal/appwrite-migration-guard">
<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/case-guard-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/case-guard-light.svg">
  <img src="./assets/case-guard-dark.svg" alt="Appwrite Migration Guard" width="100%"/>
</picture>
</a>

<details>
<summary>Case notes: problem · decision · limits</summary>
<br/>

**Problem.** A backend-as-a-service migration can change a project in ways nobody notices until something breaks.

**Decision.** Return one of three verdicts, PASS, WARN or BLOCK, each with a reason. There is no numeric confidence score, because a score would imply precision the tool does not have.

**Boundary, written down.** `docs/assurance-boundary.md` says what a PASS does and does not mean, and `docs/known-false-negatives.md` lists what the tool can miss.

**Evidence.** 225 passing Go tests, 8 commands, and a fault-injection lab. The README also reports 11 of 11 planted changes caught in a live run; I have not been able to re-run that myself.

**Status.** Self-declared pre-alpha, with no adoption claims.

</details>

<a href="https://github.com/sailwalpranjal/AetherScan">
<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/case-aether-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/case-aether-light.svg">
  <img src="./assets/case-aether-dark.svg" alt="AetherScan" width="100%"/>
</picture>
</a>

<details>
<summary>Case notes: problem · decision · limits</summary>
<br/>

**Problem.** Public air-quality sources differ in coverage, licence and rate limits, so combining them needs more than concatenation.

**Decision.** Put every source behind one registry that records licence, rate limit and provenance, then build the API on top (53 route handlers).

**My part.** Backend, on a team of four over six months.

**Limits I list myself.** The quantum module runs on a simulator and the repo claims no speed-up. The database is SQLite today, with PostgreSQL planned. The access log is in memory.

</details>

<a href="https://github.com/sailwalpranjal/NitroDB">
<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/case-nitro-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/case-nitro-light.svg">
  <img src="./assets/case-nitro-dark.svg" alt="NitroDB" width="100%"/>
</picture>
</a>

<details>
<summary>Case notes: what it shows</summary>
<br/>

**What it is.** An LSM-tree storage engine in Java with a write-ahead log, memtable, SSTables, bloom filters, MVCC snapshots, an off-heap block cache and leveled compaction.

**How I checked it.** 68 unit tests, plus JCStress concurrency tests (3 classes, 42 of 42 outcomes passed in quick mode). JMH benchmark classes exist; I publish no benchmark numbers.

</details>

Also: [SyncState](https://github.com/sailwalpranjal/syncstate), a collaborative editor on Yjs CRDTs ([live](https://syncstate.vercel.app)).

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/principles-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/principles-light.svg">
  <img src="./assets/principles-dark.svg" alt="How I work: find the decision, draw the boundary, prove it runs, write it down" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/div1-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/div1-light.svg">
  <img src="./assets/div1-dark.svg" alt="live" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/clock-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/clock-light.svg">
  <img src="./assets/clock-dark.svg" alt="My commit clock: the hours of the day at which I commit" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/live-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/live-light.svg">
  <img src="./assets/live-dark.svg" alt="Live GitHub activity" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/spotlight-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/spotlight-light.svg">
  <img src="./assets/spotlight-dark.svg" alt="This week's spotlight" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/feed-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/feed-light.svg">
  <img src="./assets/feed-dark.svg" alt="Latest commits and posts" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/div2-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/div2-light.svg">
  <img src="./assets/div2-dark.svg" alt="receipts" width="100%"/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/ledger-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/ledger-light.svg">
  <img src="./assets/ledger-dark.svg" alt="Receipts: each number and how it was verified" width="100%"/>
</picture>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="./assets/closing-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/closing-light.svg">
  <img src="./assets/closing-dark.svg" alt="Contact" width="100%"/>
</picture>

<details>
<summary>How this page builds itself</summary>
<br/>

No widget services, badges or templates. Two Python scripts draw every picture above as SVG, with the lettering turned into outlines so it looks the same on every device.

```mermaid
flowchart LR
  A[ledger.json<br/>claims and how each was checked] --> D[design.py]
  B[adsets.csv<br/>1,143 real ad sets] --> D
  C[GitHub and Dev.to APIs] --> L[live_stats.py]
  D --> S[SVG pictures<br/>dark, light, phone]
  L --> S
  S --> K{check.py}
  K -->|passes| P[this page]
  K -->|fails| X[nothing is committed]
```

- A [workflow](./.github/workflows/refresh.yml) redraws them every six hours.
- The dots in the header are the real ad sets: area is spend, filled means it produced an approved conversion.
- The accent colour changes every week.
- The robot's own commits are left out of the activity figures, so they show my work and not its.
- If GitHub cannot be reached, the last good pictures stay.

Read [the code](./scripts) to see how it works. The words, the artwork and the code are mine; see [LICENSE](./LICENSE) before reusing any of it.

</details>

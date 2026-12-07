---
title: "Independent host for the claims registry"
type: funding
status: framework
summary: "Transfer the claims registry to a host independent of the book so maintainer checks can be recorded and a filed attempt can qualify."
fundingState: open
doneState: not_started
costUsd: 10000
costUsdMax: 30000
durationMonths: 12
fte: 1
dependsOn: []
bookChapters: ["appP"]
roles:
  - Independent host
  - Registry maintainer
related:
  - external-services/ai-safety-claims
  - funding/prediction-evaluation-program
  - funding/prediction-tournament-series
  - chapters/appP
external:
  - label: "Registry site"
    url: "https://ai-safety-claims.com/"
  - label: "Governance"
    url: "https://github.com/aintelope/ai-safety-claims/blob/main/GOVERNANCE.md"
---

## Problem

The registry at ai-safety-claims.com holds the frozen contracts for markets 1–13 and 15–18. aintelope still hosts it. The registry records that this host is not independent of the book. Attempts submitted or authored by aintelope or the book author are refused. If no unconflicted maintainer is available, the human checks stay unsettled, and an unsettled check makes the attempt not qualifying. An evaluation filed in that state stays OTHER no matter what the measurements show.

## What the grant buys

The grant will:

- name a host that is independent of the book project, can merge and adjudicate inside each 60-day window, and does not trade these markets, or discloses any position and recuses;
- transfer the GitHub organization, with branch protection and a code-owners rule so only maintainers merge adjudication records, outcome files, contracts, and shared rules;
- appoint a maintainer who records the human checks a script cannot make;
- deposit snapshot tags with Zenodo, as the registry governance already requires.

The dollar band is a twelve-month retainer for that maintainer, through the 2027 evidence window. An organization that already meets the host criteria and will take the repository without a retainer can close the ask by accepting the transfer.

This grant does not run evaluations, edit frozen bars, or let a maintainer adjudicate an attempt they submitted, operated, or authored.

## Milestones

1. **Month 1:** host named; conflict check recorded.
2. **Month 2:** organization transferred; the new host sets the independence flag; maintainer appointed.
3. **Months 3–12:** each adjudication window that receives an attempt is closed by an unconflicted maintainer, and the snapshot tag is deposited.

## Success criteria

- The host is not the book project, this site, or aintelope, and the registry records that independence.
- A filed attempt by someone other than the parties refused under the current host can receive a recorded pass or fail on the human checks.
- The maintainer who records those checks did not submit, operate, or author the attempt.

## If it works

The evaluation program can file attempts that the contracts are able to score as YES or NO. Until this transfer, those attempts stay non-qualifying.

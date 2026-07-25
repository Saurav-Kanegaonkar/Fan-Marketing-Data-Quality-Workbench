# Project discovery brief

## Decision supported

Marketing leadership needs a reliable way to identify consent-eligible audiences, compare multi-channel engagement, and decide which event and campaign hypotheses deserve controlled testing.

## Stakeholder workflow and data-generating process

A CRM contributes fan attributes and consent, campaign platforms emit delivery/click/conversion events, and venue operations contributes attendance. A warehouse reconciles IDs and suppression rules before Tableau-style reporting or audience activation. Marketing, data engineering, CRM operations, event operations, and executive management use different parts of this workflow.

## Format decision

This Tier 2 non-web analytics workbench uses source-style CSVs, executable Python, portable SQL QA, ranked outputs, and rendered evidence. A web app was rejected because the immediate proof burden is warehouse QA and analytical judgment. A static dashboard alone was rejected because it hides source, consent, and reproducibility decisions.

## Data choice and assumptions

Public integrated fan/CRM/consent/event data is unavailable at this grain and would introduce privacy risk. Deterministic synthetic tables intentionally include segment differences and data defects so controls can be inspected. No output estimates actual team performance.

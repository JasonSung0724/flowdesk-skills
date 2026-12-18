---
name: threat-modeling
description: "Think through how a system or feature could be attacked before building it, and decide what to do about it. Use when designing something that handles sensitive data, money, authentication or outside input."
---

# Threat modeling

Four questions: what are we building, what can go wrong, what will we do about it, did we do a good job?

## 1. What are we building
Sketch the parts and how data moves between them: users, clients, services, data stores, third parties. Mark the **trust boundaries**: every place where data crosses from something less trusted to something more (internet to server, user to admin, one tenant to another, service to service).
List what is worth protecting: credentials, personal data, money, the ability to act as someone.

## 2. What can go wrong
At each boundary and for each asset, walk through:
- **Spoofing**: could someone pretend to be another user or service?
- **Tampering**: could data be changed in transit or at rest?
- **Repudiation**: could someone deny an action because nothing recorded it?
- **Information disclosure**: could data reach someone who shouldn't see it?
- **Denial of service**: could it be made unavailable or expensive?
- **Elevation of privilege**: could someone do more than they are allowed?
Also ask about the insider, the stolen device, the compromised dependency and the honest mistake.

## 3. What will we do
For each credible threat, choose: **mitigate** (a control), **eliminate** (remove the feature or the data), **transfer** (a provider handles it), or **accept** (written down, with a reason and an owner).
Rank by likelihood and impact; fix the worst first. Prefer designs that remove a threat over controls that guard against it: don't store what you don't need.

## 4. Check
Each mitigation becomes a requirement or a test. Revisit the model when the design changes.

## Output
A short document: the diagram, the assets, a table of threats with their rank and decision, and the open questions. Keep it proportionate: an hour for a feature, more for a system.

# ADR-0001: Use Telegram as notification channel

- **Status:** Accepted
- **Date:** 2026-12-23
- **Deciders:** FDE Nurdaulet Nassyradinov
- **Confidence:** High

## Context
We are launching an Oncall-assistant that continously receives system alerts and suggest fixes within a minute to an Engineer by notifying via Telegram.

## Considered Options
1. **MS Teams** — Widely used as a corporate notification system.
2. **Gmail** — Google's mailing system widely used among top companies.
3. **Telegram** — Widely used by IT teams and easier to manage.

## Decision
We will use Telegram as the primary notification system tool as it has simple development process and is more available than the other considered options.

## Consequences
- **Good:** Strong consistency, familiar tooling, simpler interface.
- **Bad:** Notifications can be muted or not heard if volume is low.

# ADR-0001: Use Telegram as the notification channel

- **Status:** Accepted
- **Date:** 2026-12-23
- **Deciders:** Nurdaulet Nassyradinov (FDE)
- **Confidence:** High for v1, to be reviewed before production

## Context

When an alert fires at night, the on-call engineer is probably asleep. The suggested fix must reach them within 1 minute, on a device they keep nearby, with links to the runbook and the web page. We need one channel for v1.

## Considered options

1. **Microsoft Teams:** common in companies and managed by their IT team, but it needs access to the customer's Microsoft 365 environment.
2. **Gmail:** almost everyone has email, but it is easy to miss at night and not made for urgent messages.
3. **Telegram:** a bot is free and quick to create, and sending a message takes one HTTP request.

## Decision

We will use Telegram for v1. It is the fastest way to test whether suggestions help the engineer, and it doesn't depend on access to the customer's systems.

## Consequences

- **Good:** little setup, no cost, and push notifications on the engineer's phone.
- **Bad:** incident details are stored on a third party's servers, outside the customer's control. Engineers may use personal accounts, so access must be removed by hand when someone leaves.
- **What we do about it:** messages contain only a short summary and links. Logs and customer data stay in our app.

## When to revisit

If the customer doesn't allow company data in Telegram, or before going to production, we will switch to a channel the company manages, such as Teams or Slack.

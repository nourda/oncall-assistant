# Customer brief: On-call Assistant

## About the customer

The client runs an online shop with a few services. It serves 100-1000 users a day.

## Problem

The on-call team works in one time zone, and there is no budget to hire in another. When an alert fires at night, the engineer on call often can't fix it alone, because the people who know the fix are not available.

## Solution

A virtual assistant that receives alerts from the monitoring system. For each alert, it reads the logs, searches the runbooks for a likely cause and suggests a fix. The engineer is notified on Telegram and approves or denies the fix on a web page.

## Success metric

**Reduce Mean Time to Resolve (MTTR) from 120 to 15 minutes.**

Supporting targets:

- The suggested fix arrives within 1 minute of the alert
- An engineer acknowledges the alert within 5 minutes, down from 30 (MTTA)

The starting values are assumptions, to be confirmed with the customer's incident history.

## Goals for v1

- The engineer receives a Telegram message with the suggested fix and a link to the runbook
- The alert is shown on a web page while it is awaiting approval
- The engineer can approve or deny the fix
- After approval, the app creates a Jira task with the incident, the approved fix and the approver, and the on-call engineer applies the fix
- If the fix is denied, the engineer must write a comment and the alert stays open

## Non-goals for v1

- Production-ready in the first month
- A chatbot for open questions
- Applying fixes automatically

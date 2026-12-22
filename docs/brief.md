# Interview with the customer

## About the customer

The client has an online shop with a few services. It serves 100-1000 users a day.

## Problem

On-call team are working in one time-zone. Not enough budget to hire from a different time zone. Even if someone is alerted, they can't find the fixes without communicating with others, who know the fixes, but not available.

## Solution

To create an virtual assistant to monitor the alerts. When received, it reads the logs, searches for a possible cause in runbooks and suggests a fix. The engineers are notified using Team/Slack/Telegram (to be decided). The fix waits for a human approval on a web app.

## How fast should the assistant react (MTTA)?

Mean Time to Acknowledge - 5 minutes.

## How fast an incident should be fixed (MTTR)?

Mean Time to Resolve - 15 minutes.

## Goals for v1

Create Python app for monitoring the alerts
Build LLM on top to search for and suggest fixes for incidents
Alerting system when the fix is ready and awaits for approval (Teams, Slack or Telegram)
The assistant app should notify/send alert with a suggested fix within 1 minute after Monitoring system alerts 

## Non-goals for v1

Production ready app during first 1 month
Chatbot to talk to (e.g. to look for a solution by someone's initiative)
AI agent that applies fixes


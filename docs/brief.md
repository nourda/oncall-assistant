# Customer brief: On-call Assistant

## About the customer

The client has an online shop with a few services. It serves 100-1000 users a day.

## Problem

On-call team are working in one time-zone. Not enough budget to hire from a different time zone. Even if someone is alerted, they can't find the fixes without communicating with others, who know the fixes, but not available.

## Solution

To create an virtual assistant to monitor the alerts. When received, it reads the logs, searches for a possible cause in runbooks and suggests a fix. The engineers are notified using Team/Slack/Telegram (to be decided). The fix waits for a human approval on a web app.

## How fast should the assistant react (MTTA)?

Mean Time to Acknowledge - Reduce from 30 minutes to 5 minutes.

## How fast an incident should be fixed (MTTR)?

Mean Time to Resolve - 120 minutes to 15 minutes.

## Goals for v1

- Engineer receives alerts on Teams, Slack or Telegram 
- In the alert, engineer receives a link to a suggested fix from past incidents or from runbooks
- Alert is displayed on a web page, while awaiting for approval
- Engineer is able to appove or deny fix 
- After a fix is approved, it creates a task on Jira

## Non-goals for v1

- Engineers will receive a production ready application in 1 month
- Engineers are able to use the app as a chatbot (e.g. ask different questions)

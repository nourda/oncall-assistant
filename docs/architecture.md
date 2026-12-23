# Architecture: On-call Assistant

![Architecture of the On-call Assistant: a monitoring alert goes through the API, database and worker to the engineer, who approves and applies the fix](architecture.svg)

Everything inside the panel is built in this project. Everything outside belongs to the customer or a third party.

## How one alert is handled

1. Monitoring sends an alert to the API.
2. The API saves the incident. Only then does it reply `202 Accepted`, so an alert is never confirmed and then lost.
3. The worker picks up the new incident.
4. It reads the recent logs of the affected service.
5. It searches the runbooks for a match.
6. It sends the alert, logs and runbook to the LLM and gets a suggested fix.
7. It saves the suggestion.
8. It sends the suggestion to Telegram.
9. The engineer receives it, with links to the runbook and the web page.
10. The engineer approves or denies the fix.
11. The web page loads the incident from the API and sends back the decision.
12. The API saves the decision.
13. If approved, the API creates a Jira task.
14. The engineer applies the fix.

## When something goes wrong

- **Denied:** the engineer writes a comment and the incident stays open. No Jira task is created.
- **No matching runbook:** the message says so, and no fix is suggested.
- **LLM unavailable:** the engineer still gets the alert, without a suggestion.
- **Worker crashes:** the incident is safe in Postgres and is picked up again.

## Status

Only the repository exists today. Next is the API, then Postgres. The worker, integrations and web page come later.

<details>
<summary>Editable Mermaid version</summary>

```mermaid
flowchart
    shop[Online shop]
    monitoring[Monitoring]
    logs[(Logs)]
    llm[LLM]
    telegram[Telegram]
    jira[Jira]
    engineer((Engineer))

    subgraph mine[On-call Assistant]
        api[API]
        db[("Postgres: incidents, runbooks")]
        worker[Background worker]
        web[Web page]
    end

    shop -.->|metrics| monitoring
    shop -.->|logs| logs
    monitoring -->|"1. alert (reply: 202)"| api
    api -->|2. save incident| db
    worker -->|3. pick up incident| db
    worker -->|4. read logs| logs
    worker -->|5. search runbooks| db
    worker -->|6. ask for a fix| llm
    worker -->|7. save suggestion| db
    worker -->|8. notify| telegram
    telegram -->|9. message and link| engineer
    engineer -->|10. approve or deny| web
    web -->|11. load, send decision| api
    api -->|12. save decision| db
    api -->|13. create task| jira
    engineer -->|14. apply fix| shop
```

</details>

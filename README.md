# Morning Brief Agent

## About
The **Morning Brief Agent** is a serverless AWS-powered automation that runs independently every morning without requiring any manual intervention.


## Architecture Diagram
```
                Every day @7:00 AM IST
                         │
                         ▼
          Amazon EventBridge Scheduler (triggers the agent)
                         │
                         ▼
            AWS Lambda (Python Function)
                         │
          ┌──────────────┴──────────────┐
          │                             │
          ▼                             ▼
Open-Meteo Weather API              News API
          │                             │
          └──────────────┬──────────────┘
                         ▼
                Generate Morning Brief
                         │
                         ▼
               Amazon SNS (Email Topic)
                         │
                         ▼
                 Email Notification
```

## Requirements
- An AWS Account
- Python 3.x installed
- A News API key
- Internet access

## AWS services used
The project uses the following AWS services:
- AWS Lambda
- Amazon EventBridge Scheduler
- Amazon SNS
- AWS IAM
- Amazon CloudWatch
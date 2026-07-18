# Setup Guide
This guide explains how to set up the **Morning Brief Agent** on AWS.


# Prerequisites
Before starting, ensure you have:
- An AWS Account
- Python 3.x installed
- A News API key
- Internet access


# AWS Services Used
The project uses the following AWS services:
- AWS Lambda
- Amazon EventBridge Scheduler
- Amazon SNS
- AWS IAM
- Amazon CloudWatch

## Step 1: Create an SNS Topic
1. Open the AWS Console.
2. Navigate to **Amazon SNS**.
3. Click **Create Topic**.
4. Select **Standard**.
5. Name the topic:
```
MorningBriefAgent
```
6. Create the topic.

## Step 2: Create an Email Subscription
1. Open the newly created topic.
2. Click **Create Subscription**.
Protocol:
```
Email
```
Endpoint:
```
your-email@example.com
```
3. Confirm the subscription using the email sent by AWS.

## Step 3: Create a Lambda Function
Navigate to:
```
AWS Lambda
```
Create a new function.
Settings:
| Property | Value |
|----------|-------|
| Function Name | MorningBriefAgent |
| Runtime | Python 3.x |
| Architecture | x86_64 |

Choose **Create a new execution role with basic Lambda permissions**.

## Step 4: Upload the Python Code
Replace the default Lambda code with the project source code "lambda_function.py". Deploy the function.

## Step 5: Configure Environment Variables
Open:
```
Configuration → Environment Variables
```
To get a news API, visit [GNews](https://gnews.io/login) and create an account

Add:
| Key | Description |
|-----|-------------|
| NEWS_API_KEY | Your News API key |
| SNS_TOPIC_ARN | ARN of the SNS Topic |

Example:
```
NEWS_API_KEY=xxxxxxxxxxxxxxxx
SNS_TOPIC_ARN=arn:aws:sns:region:account-id:MorningBriefAgent
```

## Step 6: Configure IAM Permissions
Open:
```
Configuration → Permissions
```
Open the Lambda execution role. Attach the policy:
```
AmazonSNSFullAccess
```
This allows Lambda to publish messages to the SNS topic.

## Step 7: Test the Lambda Function
Create a test event.
Example payload:
```json
{}
```
Click **Test**.
Verify:
- Lambda executes successfully.
- You receive the email.

## Step 8: Create an EventBridge Schedule
Navigate to:
```
Amazon EventBridge → Scheduler → Create Schedule
```
Settings:
| Property | Value |
|----------|-------|
| Schedule Type | Recurring |
| Time Zone | Asia/Kolkata |
| Cron Expression | `0 7 * * ? *` |

Target:
```
AWS Lambda
```
Select:
```
MorningBriefAgent
```
Create the schedule.

## Step 9: Verify
The workflow should now execute automatically every day at **7:00 AM IST**.

Execution Flow:
```
EventBridge Scheduler
        │
        ▼
AWS Lambda
        │
        ├── Open-Meteo API
        ├── News API
        │
        ▼
Generate Morning Brief
        │
        ▼
Amazon SNS
        │
        ▼
Email Notification
```

## Monitoring
To view execution logs:
```
AWS Console
→ CloudWatch
→ Log Groups
→ /aws/lambda/MorningBriefAgent
```

CloudWatch can be used to:
- Monitor Lambda executions
- View logs
- Debug failures
- Verify scheduled executions

# Project Complete
Once configured, the Morning Brief Agent runs automatically every day at **7:00 AM IST**, fetching weather and news updates before delivering a morning briefing via email.
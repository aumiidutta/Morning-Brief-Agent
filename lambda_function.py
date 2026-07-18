import json
import urllib.request
import boto3
import os
from datetime import datetime

sns = boto3.client("sns")

LAT = "12.944754272182141"
LON = "80.23605373120837"

NEWS_API_KEY = os.environ["NEWS_API_KEY"]
TOPIC = os.environ["SNS_TOPIC_ARN"]


def weather():
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LAT}"
        f"&longitude={LON}"
        f"&current=temperature_2m"
        f"&daily=temperature_2m_max,temperature_2m_min"
        f"&forecast_days=1"
    )

    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())

    return (
        data["current"]["temperature_2m"],
        data["daily"]["temperature_2m_max"][0],
        data["daily"]["temperature_2m_min"][0],
    )


def news():
    url = (
        f"https://gnews.io/api/v4/top-headlines"
        f"?lang=en"
        f"&country=in"
        f"&max=10"
        f"&apikey={NEWS_API_KEY}"
    )

    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())

    headlines = []

    for article in data["articles"]:
        headlines.append({
            "title": article["title"],
            "url": article["url"]
        })

    return headlines


def lambda_handler(event, context):

    temp, high, low = weather()
    headlines = news()

    today = datetime.now().strftime("%A, %d %B %Y")

    report = f"""📅 Daily Brief

Date: {today}

🌤️ Weather
Current Temperature: {temp}°C
High: {high}°C
Low: {low}°C

📰 Top 10 Headlines

"""

    for i, article in enumerate(headlines, start=1):
        report += (
            f"{i}. {article['title']}\n"
            f"   {article['url']}\n\n"
        )

    sns.publish(
        TopicArn=TOPIC,
        Subject="Daily Brief",
        Message=report
    )

    return {
        "statusCode": 200,
        "body": "Daily Brief sent successfully."
    }
"""
매주 화요일 과제 완료 여부를 묻는 슬랙봇
cron 설정: 30 9 * * 2 /usr/bin/python3 /path/to/slack_reminder.py
"""

import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

# ✅ 여기에 본인 설정을 입력하세요
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")
CHANNEL_ID = "C0AG7539E3E"
MESSAGE = "혹시.. 과제를 완료하셨나요..?"


def send_reminder():
    client = WebClient(token=SLACK_BOT_TOKEN)
    try:
        response = client.chat_postMessage(
            channel=CHANNEL_ID,
            text=MESSAGE,
        )
        print(f"✅ 메시지 전송 성공! ts={response['ts']}")
    except SlackApiError as e:
        print(f"❌ 전송 실패: {e.response['error']}")


if __name__ == "__main__":
    send_reminder()

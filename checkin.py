import requests
import datetime
from cookies import cookies_dict

def build_cookie_string(cookies):
    return "; ".join([f"{key}={value}" for key, value in cookies.items()])

headers = {
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "Origin": "https://act.hoyolab.com",
    "Referer": "https://act.hoyolab.com/",
    "User-Agent": "Mozilla/5.0",
    "x-rpc-app_version": "2.34.1",
    "x-rpc-client_type": "5",
    "Cookie": build_cookie_string(cookies_dict)
}

def game_checkin(url):
    try:
        response = requests.post(url, headers=headers)
        result = response.json()

        print("Time:", datetime.datetime.now())
        print("Status Code:", response.status_code)
        print("Response:", result)

        message = result.get("message", "")

        if "Not logged in" in message:
            print("❌ Cookie expired or invalid. Update your cookies.")
        elif result.get("retcode") == 0:
            print("✅ Check-in successful!")
        elif result.get("retcode") == -5003:
            print("⚠️ Already checked in today.")
        else:
            print("ℹ️ Unknown response:", message)

    except Exception as e:
        print("❌ Error:", e)


def genshin_checkin():
    url = "https://sg-hk4e-api.hoyolab.com/event/sol/sign?act_id=e202102251931481"
    print("Genshin status")
    game_checkin(url)

def honkai_checkin():
    url = 'https://sg-public-api.hoyolab.com/event/luna/os/sign?act_id=e202303301540311'
    print("Honkai status")
    game_checkin(url)

def zzz_checkin():
    url = 'https://sg-act-nap-api.hoyolab.com/event/luna/zzz/os/sign?lang=en-us&act_id=e202406031448091'
    print("zzz status")
    game_checkin(url)


# ▶️ Run once
if __name__ == "__main__":
    genshin_checkin()
    honkai_checkin()
    # zzz_checkin()
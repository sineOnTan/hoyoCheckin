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
    # "Cookie": build_cookie_string(cookies_dict) // added in the caller function (checkin_game)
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
            return {"error": "cookies"}
        elif result.get("retcode") == 0:
            print("✅ Check-in successful!")
        elif result.get("retcode") == -5003:
            print("⚠️ Already checked in today.")
        else:
            print("ℹ️ Unknown response:", message)
            return {"error": "uknown"}

    except Exception as e:
        print("❌ Error:", e)
        return {"error": "exception"}


def genshin_checkin():
    url = "https://sg-hk4e-api.hoyolab.com/event/sol/sign?act_id=e202102251931481"
    print("Genshin status")
    return game_checkin(url)

def honkai_checkin():
    url = 'https://sg-public-api.hoyolab.com/event/luna/os/sign?act_id=e202303301540311'
    print("Honkai status")
    return game_checkin(url)

def zzz_checkin():
    url = 'https://sg-act-nap-api.hoyolab.com/event/luna/zzz/os/sign?lang=en-us&act_id=e202406031448091'
    print("zzz status")
    return game_checkin(url)

def checkin_game(cookies, genshin, honkai, zzz):
    headers["Cookie"] = build_cookie_string(cookies)
    errors = []
    if (genshin):
        res = genshin_checkin()
        if res is not None:
            res["game"] = "genshin"
            errors.append(res)
    if (honkai):
        res = honkai_checkin()
        if res is not None:
            res["game"] = "honkai"
            errors.append(res)
    if(zzz):
        res = zzz_checkin()
        if res is not None:
            res["game"] = "zzz"
            errors.append(res)
    return errors


# ▶️ Run once
if __name__ == "__main__":
    checkin_game(cookies_dict, True, True, True)
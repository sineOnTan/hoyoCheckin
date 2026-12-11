
import requests
import datetime
from cookies import cookies_dict


def build_cookie_string(cookies):
    return "; ".join(f"{key}={value}" for key, value in cookies.items())


headers = {
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "Origin": "https://act.hoyolab.com",
    "Referer": "https://act.hoyolab.com/",
    "User-Agent": "Mozilla/5.0",
    "x-rpc-app_version": "2.34.1",
    "x-rpc-client_type": "5",
}


def game_checkin(url, extra_headers=None):
    try:
        request_headers = headers.copy()

        if extra_headers:
            request_headers.update(extra_headers)

        response = requests.post(
            url,
            headers=request_headers,
            timeout=20
        )

        result = response.json()

        print("Time:", datetime.datetime.now())
        print("Status Code:", response.status_code)
        print("Response:", result)

        retcode = result.get("retcode")
        message = result.get("message", "")

        if retcode == 0:
            print("✅ Check-in successful!")
            return None

        elif retcode == -5003:
            print("⚠️ Already checked in today.")
            return None

        elif retcode == -500012:
            print("⚠️ Check-in event has ended or is unavailable.")

        elif "Not logged in" in message:
            print("❌ Cookie expired or invalid.")

            return {"error": "cookies"}

        else:
            print(f"❌ Unknown response: {message} ({retcode})")

        return {
            "error": "checkin_failed",
            "retcode": retcode,
            "message": message
        }

    except requests.exceptions.RequestException as e:
        print("❌ Network error:", e)
        return {"error": "network"}

    except Exception as e:
        print("❌ Error:", e)
        return {"error": "exception"}


# Genshin Impact
def genshin_checkin():
    url = (
        "https://sg-hk4e-api.hoyolab.com/event/sol/sign?act_id=e202102251931481"
    )

    print("\nGenshin Impact status")
    return game_checkin(url)


# Honkai: Star Rail
def honkai_checkin():
    url = (
        "https://sg-public-api.hoyolab.com/event/luna/os/sign?act_id=e202303301540311"
    )

    print("\nHonkai: Star Rail status")
    return game_checkin(url)


# Zenless Zone Zero
def zzz_checkin():
    url = (
        "https://sg-act-nap-api.hoyolab.com/event/luna/zzz/os/sign?lang=en-us&act_id=e202406031448091"
    )

    print("\nzzz status")

    return game_checkin(
        url,
        extra_headers={
            "x-rpc-signgame": "zzz"
        }
    )

# Petit Planet
def petitplanet_checkin():
    url = (
        "https://sg-act-public-api.hoyolab.com/"
        "event/luna/hyg/os/sign"
        "?lang=en-us&act_id=e202611201450041"
    )

    print("\nPetit Planet status")

    return game_checkin(
        url,
        extra_headers={
            "x-rpc-signgame": "hyg"
        }
    )



def checkin_game(cookies, genshin=True, honkai=True, zzz=True, pp = True):

    headers["Cookie"] = build_cookie_string(cookies)

    errors = []

    games = [
        ("genshin", genshin, genshin_checkin),
        ("honkai", honkai, honkai_checkin),
        ("zzz", zzz, zzz_checkin),
        ("petit", pp, petitplanet_checkin),
    ]

    for game_name, enabled, checkin_function in games:

        if not enabled:
            continue

        result = checkin_function()

        if result is not None:
            result["game"] = game_name
            errors.append(result)

    return errors


# Run once
if __name__ == "__main__":

    checkin_game(
        cookies_dict,
        genshin=True,
        honkai=True,
        zzz=True,
        pp=True
    )

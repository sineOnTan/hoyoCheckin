import requests
import datetime

url = 'https://sg-hk4e-api.hoyolab.com/event/sol/sign?lang=en-us&act_id=e202102251931481';

cookies_dict = {
    "ltoken_v2": "v2_CAISDGM5b3FhcTNzM2d1OBokOGQ2YmM5MDQtZTlkMy00MzgyLTljOGEtZTZjNmZjZGU2NzYwIMHKmsgGKJyqs-EFMLDG1hZCC2Jic19vdmVyc2Vh.vnLQaQAAAAAB.MEUCIQCfkYbT8mZmVVKfFheg8LJQSe-6yARB5ev23sqjEFsWlwIgZKLJE7mfIZcnpWzfqHZI8mK4fXevmU0QZuTW_eNuyaU",
    "ltuid_v2": "47555376",
    "ltmid_v2": "1c2v1n1mnj_hy",
    "cookie_token_v2": "v2_CAQSDGM5b3FhcTNzM2d1OBokOGQ2YmM5MDQtZTlkMy00MzgyLTljOGEtZTZjNmZjZGU2NzYwIJ3lwc4GKN3MurwCMLDG1hZCC2Jic19vdmVyc2VhagJTRw.nXLQaQAAAAAB.MEUCIQC4DMATXvH_LmZRj4YYbQWExME8JDYtnUmpxM0LIG73ngIgJ-EKyjWK6k8PE7dSopZ6qCwdgq0PJlxLYtlhIrIIZS8",
    "account_id_v2": "47555376",
    "account_mid_v2": "1c2v1n1mnj_hy",
    "ma_passport_region": "SG"
}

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

data = {
    "act_id": "e202102251931481"
}

def game_checkin(url):
    try:
        response = requests.post(url, headers=headers, json=data)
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
    url = "https://sg-hk4e-api.hoyolab.com/event/sol/sign"
    print("Genshin status")
    game_checkin(url)

def honkai_checkin():
    url = 'https://sg-public-api.hoyolab.com/event/luna/os/sign?act_id=e202303301540311'
    print("Honkai status")
    game_checkin(url)


# ▶️ Run once
if __name__ == "__main__":
    genshin_checkin()
    honkai_checkin()
from checkin import checkin_game
from group_cookies import cookies_vect

if __name__ == "__main__":
    error_accounts = []
    for person in cookies_vect:
        res = checkin_game(person["cookie_details"], person["games"]["genshin"], person["games"]["honkai"], person["games"]["zzz"])
        if res is not None:
            error_accounts.append([person["user"], res])
    for error in error_accounts:
        print(error)
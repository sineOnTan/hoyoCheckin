
import importlib
import pkgutil
import cookie_folder

from checkin import checkin_game


def load_accounts():
    accounts = []

    for module_info in pkgutil.iter_modules(cookie_folder.__path__):
        module = importlib.import_module(
            f"cookie_folder.{module_info.name}"
        )

        print(f"Loaded: {module_info.name}")

        accounts.append({
            "user": module_info.name,
            "cookie_details": module.cookies_dict,
            "games": {
                "genshin": module.genshin,
                "honkai": module.honkai,
                "zzz": module.ZZZ
            }
        })

    return accounts


def main():
    accounts = load_accounts()

    print(f"\nLoaded {len(accounts)} accounts.\n")

    error_accounts = []

    for person in accounts:
        try:
            res = checkin_game(
                person["cookie_details"],
                person["games"]["genshin"],
                person["games"]["honkai"],
                person["games"]["zzz"]
            )

            if res is not None:
                error_accounts.append([person["user"], res])

        except Exception as e:
            error_accounts.append([person["user"], str(e)])

    print("\nErrors:")

    for error in error_accounts:
        print(error)


if __name__ == "__main__":
    main()

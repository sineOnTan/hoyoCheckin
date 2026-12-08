Automates check ins for hoyo games on the command line.

Post "cookie_grabber.js" into the console to grab the majority of cookies (some are unavailable). Grab the rest from your cookies tab in inspect element.

You will need to create a file called "cookies.py" in the same folder that looks like the code below.

cookies_dict = {
    "ltoken_v2": "VALUE",
    "ltuid_v2": "VALUE",
    "ltmid_v2": "VALUE",
    "cookie_token_v2": "VALUE",
    "account_id_v2": "VALUE",
    "account_mid_v2": "VALUE",
}

Afterwards open task scheduler and press "Create Task".
Some things to add are triggers and Actions.

For Triggers set up a time roughly after the reset and make sure to tick "Run task as soon as possible after a scheduled start is missed" in Settings.

For the Actions I would recommend consulting some LLM on your specific commands as this varies from folders and PC's. For example, I am running mine inside WSL (Windows Subspace for Linux)

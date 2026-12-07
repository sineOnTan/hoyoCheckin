const targetCookies = [
    "ltoken_v2",
    "ltuid_v2",
    "ltmid_v2",
    "cookie_token_v2",
    "account_id_v2",
    "account_mid_v2"
];

const cookieMap = Object.fromEntries(
    document.cookie.split(";").map(cookie => {
        const index = cookie.indexOf("=");
        if (index === -1) return null;

        return [
            cookie.slice(0, index).trim(),
            cookie.slice(index + 1).trim()
        ];
    }).filter(Boolean)
);

const cookies_dict = {};

for (const name of targetCookies) {
    cookies_dict[name] = cookieMap[name] ?? "NOT_ACCESSIBLE";
}

console.log("HoYoverse Cookies:");
console.log(cookies_dict);

console.log("\nPython dictionary:");
console.log(
    "cookies_dict = " +
    JSON.stringify(cookies_dict, null, 4)
);

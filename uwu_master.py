import itertools
from socket import timeout
from ssl import RAND_bytes
import threading
import time
import curses
import os

from playwright.sync_api import sync_playwright

from uwu_kernel import CtrlHub #, open_chat, chat_list

from render_tui import uwu_interface
from auth import auth
import tomllib



def entrance(page) -> bool:
    try:
        page.wait_for_selector(".chatlist", timeout=60000)
        page.wait_for_timeout(5000)
        return True
    except Exception:
        return False




def load_config():
    with open("config/config.toml", "rb") as f:
        return tomllib.load(f)



def main():
    os.system('clear')

    PINK = "\033[38;2;255;182;193m"
    RESET = "\033[0m"
    print(PINK)
    print(r"                      _       _")
    print(r" _  ___ __ ___  _    | |_ ___| |___ __ _ _ _ __ _ _ __")
    print(r"| || \ V  V / || |___|  _/ -_) / -_) _` | '_/ _` | '  \ ")
    print(r" \_,_|\_/\_/ \_,_|    \__\___|_\___\__, |_| \__,_|_|_|_|")
    print(r"                                   |___/")
    print("developer: inetdd")
    print("official telegram channel: uwu_telegrams")
    print(RESET)


    stop= threading.Event()
    threading.Thread(target=lambda:[print(PINK + f"\ruwu-telegram Loads{'.' * (i % 4)}  " + RESET, end="", flush=True)
        or time.sleep(0.5) for i in itertools.count() if not stop.is_set()],
        daemon=True
    ).start()

    cfg = load_config()

    if(cfg["proxy"]["mode"] == "none"):
        proxy = None
    elif(cfg["proxy"]["mode"] == "activate"):
        proxy={"server": cfg["proxy"]["server"]}


    with sync_playwright() as p:
        browser = p.firefox.launch_persistent_context(
            user_data_dir=cfg["sessions"]["path"],
            headless=cfg["headless"]["mode"],
            proxy=proxy,
            firefox_user_prefs={"network.proxy.socks_remote_dns": cfg["firefox"]["socks_remote_dns"]}
            )


        page = browser.new_page()
        page.goto("https://web.telegram.org/k/", timeout=60000)
        stop.set()

        if(entrance(page)):
            page.goto("https://web.telegram.org/k/#@uwu_telegrams")
            page.wait_for_timeout(5000)
            btn = page.locator("button:has-text('SUBSCRIBE')").first

            if btn.count() > 0:
                btn.click()
        else:
            page.goto("https://web.telegram.org/k/", timeout=60000)
            page.wait_for_timeout(5000)
            auth(page)


        tui=uwu_interface(page, cfg)
        curses.wrapper(tui.render)



if(__name__ == "__main__"):
    main()

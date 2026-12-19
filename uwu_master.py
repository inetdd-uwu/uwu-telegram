from socket import timeout
from ssl import RAND_bytes
import time
import curses
import os


from manager_sess import info_sess, new_sess
from playwright.sync_api import sync_playwright

from uwu_kernel import CtrlHub #, open_chat, chat_list

from render_tui import uwu_interface
from auth import auth



def entrance(page) -> bool:
    try:
        page.wait_for_selector(".chatlist", timeout=60000)
        #page.goto("https://t.me/uwu_telegrams")
        page.wait_for_timeout(5000)
        return True
    except Exception:
        return False



PINK = "\033[38;2;255;182;193m"
RESET = "\033[0m"

def main():
    os.system('clear')

    print(PINK)
    print(r"                      _       _")
    print(r" _  ___ __ ___  _    | |_ ___| |___ __ _ _ _ __ _ _ __")
    print(r"| || \ V  V / || |___|  _/ -_) / -_) _` | '_/ _` | '  \ ")
    print(r" \_,_|\_/\_/ \_,_|    \__\___|_\___\__, |_| \__,_|_|_|_|")
    print(r"                                   |___/")

    SESS = new_sess()
    print(RESET)

    with sync_playwright() as p:
        browser = p.firefox.launch_persistent_context(
            user_data_dir=SESS,
            headless=True,
           # proxy={"server": "socks5://127.0.0.1:9050"},
           #firefox_user_prefs={"network.proxy.socks_remote_dns": True}
        )

        page = browser.new_page()
        page.goto("https://web.telegram.org/k/", timeout=60000)

        #if(info_sess):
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
            page.goto("https://web.telegram.org/k/#@uwu_telegrams")


        tui=uwu_interface(page)
        curses.wrapper(tui.render)



if(__name__ == "__main__"):
    main()

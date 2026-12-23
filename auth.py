import os
import pwd
from socket import timeout
from playwright.sync_api import Page
import sys
from getpass import getpass

def auth(page):
    page.wait_for_timeout(3000)

    btn = page.locator(
        "button:has-text('Log in by phone number'), "
        "button:has-text('Войти по номеру телефона')"
    ).first

    if(btn.count() > 0):
        btn.click()
        page.wait_for_timeout(2000)

    phone_input = page.locator("div.input-field-phone div.input-field-input").first
    phone_input.wait_for(state="visible", timeout=60000)

    phone = "".join(c for c in input("phone >>> # ") if c.isdigit())
    phone_input.click()
    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    page.keyboard.type(phone)
    page.keyboard.press("Enter")

    page.wait_for_timeout(5000)

    code = "".join(c for c in input("Code >>> # ") if c.isdigit())
    code_input = page.locator("input[autocomplete='one-time-code']").first
    code_input.wait_for(state="visible", timeout=30000)
    code_input.fill(code)
    code_input.press("Enter")

    page.wait_for_timeout(3000)

    if(page.locator("input[type='password']").count() > 0):
        pwd = getpass("Password >>> # ").strip()
        page.locator("input[type='password']").first.fill(pwd)
        page.keyboard.press("Enter")

    page.wait_for_selector(".chatlist", timeout=60000)










#inetdd)

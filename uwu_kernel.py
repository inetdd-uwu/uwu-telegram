
import curses
import os
import shutil
from playwright.sync_api import Page
import sys


#class CtrlUser

class Extractor:
    def __init__(self, page : Page):
        self.page = page
        self.select = 0

    def set_select(self, value): self.select = value
    def get_select(self): return self.select


    def chat_list(self):
        self.page.wait_for_selector(".chatlist", state="attached", timeout=15000)
        chat_node = self.page.locator(".chatlist [data-peer-id]").all()
        chat_name = []
        for n in chat_node:
            name = n.evaluate("""el => {
                const row = el.closest('.row');
                if (row) {
                    const t = row.querySelector('.user-title');
                    if (t && t.innerText.trim()) return t.innerText.trim();
                }
                return '';
            }""")
            if not name:
                text = n.inner_text().strip()
                name = text.split('\n')[0].strip() if text else ""
            if name and name not in chat_name:
                chat_name.append(name)
        return chat_name

    def _get_current_nick(self):
         nickname = self.chat_list()
         if(not nickname):
             return "unknown"
         return nickname[self.select] #должен открываться 1 чат а открывается канал

    def get_mess(self, limit=1000):
        try:
            self.page.locator(".bubbles").first.evaluate("el => el.scrollTop = el.scrollHeight")
            #self.page.wait_for_timeout(1000)
        except Exception:
            pass

        try:
             self.page.wait_for_selector("[data-mid]")
        except Exception:
           return []

        nodes = self.page.locator("[data-mid] .message").all_inner_texts()
        out_nodes = self.page.locator("[data-mid].is-out .message").all_inner_texts()
        out_set = set(t.strip().replace('\n', ' ') for t in out_nodes)

        mess = []
        for n in nodes[:limit]:
            text = n.strip().replace('\n', ' ').strip()
            if not text:
                continue
            if text in out_set:

                mess.append(f"uwu-user: {text}")
            else:
               nick = self._get_current_nick()
               mess.append(f"{nick}: {text}")
        return mess




class  CtrlChat:
    def __init__(self, page : Page, ext : Extractor):
        self.page = page
        self.ext = ext


    def inputs(self, stdscr, y, x):
        curses.curs_set(1)
        stdscr.timeout(-1)
        stdscr.move(y,x)
        stdscr.refresh()
        text = stdscr.getstr(y,x,100).decode('utf-8')
        stdscr.timeout(200)
        curses.curs_set(0)

        return text


    def sendd(self,text):
        self.page.locator("div.input-message-input").fill(text)
        self.page.locator("div.input-message-input").press("Enter")


    def scroll_chat(self, key, cfg):
        if(key == ord(cfg["bind"]["scrl_chat_up"])):
            self.page.locator(".bubbles").hover()
            self.page.mouse.wheel(0, -500)

        if(key == ord(cfg["bind"]["scrl_chat_low"])):
            self.page.locator(".bubbles").hover()
            self.page.mouse.wheel(0, 500)

    def subb(self,key, cfg):
        btn = self.page.locator("button:has-text('SUBSCRIBE')").first
        if(key==ord(cfg["bind"]["sub"])):
            self.page.wait_for_timeout(5000)
            btn.click()


class CtrlChatList:
    def __init__(self, page : Page, ext : Extractor):
        self.page = page
        self.ext = ext

    def open_chat(self, chat_name):
        self.page.get_by_text(chat_name).first.click(force=True)

    def scroll_chatlist(self, key, cfg):
        contact = self.ext.chat_list()
        if(not contact):
            return

        lencontact = len(contact)
        bindup = cfg["bind"]["scrl_chatlist_up"]
        bindlow = cfg["bind"]["scrl_chatlist_low"]

        if (key == ord(bindup)):
            self.ext.set_select(self.ext.get_select() - 1)
            if (self.ext.get_select() < 0):
               self.ext.set_select(lencontact - 1)
            self.open_chat(contact[self.ext.get_select()])



        elif (key == ord(bindlow)):
            self.ext.set_select(self.ext.get_select() + 1)
            if (self.ext.get_select() >= lencontact):
                self.ext.set_select(0)
            self.open_chat(contact[self.ext.get_select()])



class CtrlHub:

    def __init__(self, page : Page):
        self.page = page
        self.ext = Extractor(page)
        self.ctrlchat = CtrlChat(self.page, self.ext)
        self.ctrlchatlist = CtrlChatList(self.page, self.ext)

    #def get_current_nick(self): return self.ext._get_current_nick()
    def get_chatlist(self): return self.ext.chat_list()
    def sendd(self,text): self.ctrlchat.sendd(text)
    def inputs(self,stdscr, y, x): return self.ctrlchat.inputs(stdscr, y, x)
    def scroll_chatlist(self,key,cfg): self.ctrlchatlist.scroll_chatlist(key, cfg)
    def scroll_chat(self,key, cfg): self.ctrlchat.scroll_chat(key, cfg)
    def get_message(self): return self.ext.get_mess()
    def subb(self,key, cfg): self.ctrlchat.subb(key, cfg)
    def open_one_chat(self): self.ctrlchatlist.open_chat(self.ext.chat_list()[0])

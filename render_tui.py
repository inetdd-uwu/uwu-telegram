from posix import nice

from sys import stdlib_module_names

from asyncio import timeout
import os
from unicodedata import name
import curses

from uwu_kernel import CtrlHub


class uwu_interface:
    def __init__(self, page, cfg=None):
        self.page = page
        self.ctrlhub = CtrlHub(page)

        self.width_contact = 25
        self.height_contact = 50
        self.width_chat = 120
        self.height_chat = 40
        self.width_konsole = 60
        self.height_konsole = 100

        self.cfg = cfg or {}

    def konsole(self,text):
        lines = []
        lines.append("#" * self.width_konsole)
        value=self.width_konsole - 4
        lines.append(f"{text:<{value}}")
        lines.append("#" * self.width_konsole)
        return lines

    def chatlist(self):
        lines=[]
        lines.append("#" * self.width_contact)
        contact = self.ctrlhub.get_chatlist()
        avline = self.height_contact - 2
        value = self.width_contact - 2

        for i in range(avline):
            if i < len(contact):
                name=contact[i].split('\n')[0].strip()
                lines.append(f"{name:<{value}}")
            else:
                lines.append(f"{' ' * value}")

        lines.append("#" * self.width_contact)
        return lines

    def message(self,mess):
         lines=[]
         lines.append("-UWU-TELEGRAM-".center(self.width_chat, "#"))
         avline = self.height_chat - 4

         import textwrap
         all_lines=[]
         for m in mess:
             cl_msg= m.replace('\n', ' ').strip()
             if(cl_msg):
                 wrap = textwrap.wrap(cl_msg, width=self.width_chat - 4)
                 all_lines.extend(wrap)

         vis_lines=all_lines[:avline]

         for i in range(avline):
             if(i < len(vis_lines)):
                 lines.append(f"#{vis_lines[i]:<{self.width_chat - 3}} ")
             else:
                 lines.append(f"# {' ' * (self.width_chat - 4)} ")

         lines.append("#" * self.width_chat)
         return lines




    def render(self, stdscr):
         self.ctrlhub.open_one_chat()
         curses.start_color()
         curses.init_pair(1, 212, curses.COLOR_BLACK)
         PINK=curses.color_pair(1)

         curses.curs_set(0)
         text=""

         while True:
             stdscr.clear()
             h, w = stdscr.getmaxyx()
             self.width_contact = max(20, int(w * 0.25))
             self.width_chat = w - self.width_contact
             self.height_contact = h - 3
             self.height_chat = h - 3
             self.width_konsole = w

             messages=self.ctrlhub.get_message()
             left_lines=self.chatlist()
             right_lines=self.message(messages)

             for i, (l, r)  in enumerate(zip(left_lines, right_lines)):
                 if(i>=h-3): break

                 stdscr.addstr(i,0,l,PINK)
                 stdscr.addstr(i,self.width_contact, r, PINK)


             bott_lines=self.konsole(text)
             bott_y=h - len(bott_lines)
             for i, line in enumerate(bott_lines):
                 try:
                     stdscr.addstr(bott_y + i, 0, line[:w], PINK)
                 except curses.error:
                     pass


             stdscr.refresh()
             stdscr.timeout(200)

             key = stdscr.getch()

             if (key == ord(self.cfg["bind"]["exit"])): break


             self.ctrlhub.scroll_chatlist(key,self.cfg)

             self.ctrlhub.scroll_chat(key,self.cfg)

             self.ctrlhub.subb(key, self.cfg)

             if(key == ord(self.cfg["bind"]["input"])):
                 stdscr.refresh()
                 text=self.ctrlhub.inputs(stdscr,bott_y+1,0)
                 if(text):
                     self.ctrlhub.sendd(text)
                     text=""

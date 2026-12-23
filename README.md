uwu-telegram

TUI-клиент Telegram Web на Python: Playwright + curses.

Версия тестовая и сырая. Возможны баги и нестабильная работа.

Возможности

· Вход через консоль: телефон, код, 2FA
· Сохранение сессии
· Двухпанельный TUI: список чатов + сообщения + консоль ввода
· Розовая тема

Стек

Python 3.12, Playwright (Firefox), curses, Nix

Структура

uwu-telegram/
├── shell.nix
├── uwu_master.py
├── uwu_kernel.py
├── render_tui.py
├── manager_sess.py
└── README.md
Запуск

nix-shell shell.nix
python3 uwu_master.py
Управление

Клавиша Действие
e / d предыдущий / следующий чат
w / s скролл сообщений
i ввод сообщения
q выход


связь с разработчиком - telegram @inetdd / @newinetdd


readme написан ии / большe ии нигде не был использован

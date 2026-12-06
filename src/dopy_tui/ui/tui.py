import curses
from dopy_tui.ui.state import UIState
from dopy_tui.ui.view import render
from dopy_tui.ui.controller import handle_key

def start_tui(taskList, handler):
    def loop(stdscr):
        curses.curs_set(0)
        stdscr.keypad(True)
        state = UIState()
        while state.running:
            render(stdscr, taskList, state)
            key = stdscr.getch()
            handle_key(key, taskList, handler, state)

    curses.wrapper(loop)


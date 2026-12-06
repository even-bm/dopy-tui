import curses

def render(stdscr, taskList, state):
    stdscr.erase()
    height, width = stdscr.getmaxyx()

    listwin_height = max(0, height)

    for row in range(listwin_height):
        index = state.scroll_offset + row
        if index >= taskList.get_len():
            break
        if index == state.cursor:
            attribute = curses.A_REVERSE
        else:
            attribute = curses.A_NORMAL
        stdscr.addnstr(row + 1, 0, f" {taskList[index]}", width, attribute)

    stdscr.refresh()

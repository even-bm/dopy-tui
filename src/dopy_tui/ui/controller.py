import curses

def handle_key(key, taskList, handler, state):
    if state.mode == "INPUT":
        handle_input_mode(key, taskList, handler, state)
        return

    match key:
        # Navigation
        case 113: # q
            state.running = False
        case 106 | curses.KEY_DOWN: # j or DOWN
            state.cursor = min(state.cursor + 1, taskList.get_len() - 1)
        case 107 | curses.KEY_UP: # k or UP
            state.cursor = max(state.cursor - 1, 0)

        # Logic
        case 97: # a
            state.mode = "INPUT"
            state.input_buffer = ""
        case 116: # t
            taskList.toggle_index(state.cursor)
            handler.save_dict(taskList.to_dict())
        case 114: # r
            taskList.remove_index(state.cursor)
            handler.save_dict(taskList.to_dict())
            state.cursor = max(0, min(state.cursor, taskList.get_len() -1 ))

def handle_input_mode(key, taskList, handler, state):
    match key:
        case 27: # ESC
            state.mode = "NORMAL"
            state.input_buffer = ""
        case 10 | 13 | curses.KEY_ENTER: # ENTER
            if state.input_buffer.strip():
                taskList.add_task(state.input_buffer.strip())
                handler.save_dict(taskList.to_dict())
            state.mode = "NORMAL"
            state.input_buffer = ""
        case 8 | 127 | curses.KEY_BACKSPACE: # BACKSPACE
            state.input_buffer = state.input_buffer[:-1]
        case k if 32 <= k <= 126: # Printable ASCII
            state.input_buffer += chr(key)


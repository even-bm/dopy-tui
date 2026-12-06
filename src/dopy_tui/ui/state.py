class UIState:
    def __init__(self, cursor = 0, scroll_offset = 0, mode = "NORMAL", input_buffer = "", running = True):
        self.cursor = cursor
        self.scroll_offset = scroll_offset
        self.mode = mode
        self.input_buffer = input_buffer
        self.running = running



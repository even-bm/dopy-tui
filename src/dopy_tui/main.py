from dopy_tui.ui.tui import start_tui
from dopy_tui.model.tasklist import TaskList
from dopy_tui.storage.csv_handler import Handler
from dopy_tui.storage.default_data_path import default_data_path
def main():
    handler = Handler(default_data_path())
    taskList = TaskList()
    taskList.from_dict(handler.load_dict())
    start_tui(taskList, handler)

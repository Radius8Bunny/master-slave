import sys
import os
module_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', './libs/'))
sys.path.append(module_path)
#ignore warning <pylance is dumb>
from caller import handle, to_str, assign_slave

master_d = "./master/master_data.txt"
slave_dir  = "./slave/"

me = "slave_1"

data = []

#handle(master_d, "w", "hi from slave 1")

def clear_me(): # used for slaves
    handle(assign_slave(1), "w", "")

def main_loop():
    global run_loop
    while run_loop:
        # keep scanning for any difference in master_data_text
        r = to_str(handle(master_d, "r", None))
        if r == "terminate":
            handle(assign_slave(1), "w", f"{me} terminated")
            run_loop = False
        elif r == "serve_data":
            clear_me()
            handle(assign_slave(1), "w", f"{to_str(str(data))}")
            handle(master_d, "w", "")
        print(r)

run_loop = True
main_loop()
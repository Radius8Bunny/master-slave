# master slave architecture implementation using shared storage

# INSTRUCTIONS
# run master from main directory only


import sys
import os
module_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', './libs/'))
sys.path.append(module_path)
#ignore warning <pylance is dumb>
from caller import handle, to_str, assign_slave, exec_chain

master_d = "./master/master_data.txt"
slave_dir  = "./slave/"

# print(to_str(handle(assign_slave(1), "r", None)))

handshake_chain = ["welcome_text", "serve_data", "terminate"]

def main():
    global run_loop
    while run_loop:
        data = exec_chain(handshake_chain, 1, 1) # capture the serve data
        r = to_str(handle(assign_slave(1), "r", None))
        if r == "slave_1 terminated":
            print("slave 1 terminated the handshake")
            handle(master_d, "w", "") # clear the data
            run_loop = False
    return data

run_loop = True
data = main()
print(data)
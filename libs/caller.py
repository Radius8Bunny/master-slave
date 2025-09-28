# simple interface that takes the name of a file and reads or writes content to it
from time import sleep

slave_dir  = "./slave/"
master_d = "./master/master_data.txt"

def write(fd, data):
    with open(fd, "w") as file:
        file.write(data)

def read(fd):
    with open(fd, "r") as file:
        r = file.readlines()
        return r

def handle(fd, oper, data): 
    # fd - filename
    # oper - operation to be performed

    if oper == "w":
        write(fd, data)
    elif oper == "r" and data == None:
        r = read(fd)
        return r
    
def to_str(ts : str):
    temp = ""
    for i in ts:
        temp += i
    return temp

def assign_slave(i):
    return slave_dir + "slave_" + str(i) + "_data.txt"


def exec_chain(chain, read, slave):
    i = 0 # welcome, serve, data
    r = None
    while i < len(chain):  
        current_cmd = chain[i]
        handle(master_d, "w", current_cmd)
        sleep(0.25)
        if i == read:
            r = handle(assign_slave(slave), "r", None)
        sleep(0.25) # buffer time to make capturing handshake easier
        i += 1
    return r
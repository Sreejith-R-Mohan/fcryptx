from lib.Arguments import Arguments
from algorithms.Aes import Aes
from algorithms.Des import Des
from algorithms.Rsa import Rsa



import sys
from cryptography.fernet import Fernet
Arguments(sys.argv)



def help():
    print("Usage: fcrypt--algorithm <algorithm> --key <my_secretkey> --file <path> --out_file<path>")


class Encrypt:
    def __init__(self):
        # Arguments(sys.argv)
        pass

    data = 'Hello world'
    key = 'mysecretkey'
    a = Aes(data, key, 128)
    # print(a.encrypt())

    print(a.decrypt(a.encrypt()))
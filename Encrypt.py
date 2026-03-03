from lib.Arguments import Arguments
from algorithms.Aes import Aes
import sys
from pathlib import Path

@staticmethod
def help():
    print("Usage: fcrypt --algorithm <algorithm> --key <my_secretkey> --file <path> [--out_file <path>")

        

    # data = 'Hello world'
    # key = 'mysecretkey'
    # a = Rsa(key, 128)
    # # print(a.encrypt())

    # print(a.decrypt(a.encrypt(data)))
class Encrypt:
    def __init__(self,args: Arguments):
        self.args = args

    @classmethod
    def cli_args(cls):
        args = Arguments(sys.argv)
        return cls(args)

    def run(self):
        arg = self.args

        print(self.args.command)
        print(self.args.optionValues)
        print(self.args.options)
        print(self.args.args)


        if not arg.hasOption('--file'):
            raise ValueError("File name should not be empty")
        
        file = Path(arg.getOptionValue('--file'))


        if not file.exists():
            raise FileNotFoundError("File does not exist")

        if not arg.hasOption('--key'):
            raise ValueError("Enter the key value")

        if not arg.hasOption('--algorithm'):
            raise ValueError("Enter a valid AES algorithm")
        

        secret_key =  arg.getOptionValue('--key')
        algorithm = arg.getOptionValue('--algorithm')

        bit_length = self._parse_algorithm(algorithm)
        data = None
        with open(file, 'r') as fp:
            data = fp.read()

        aes = Aes(secret_key)
        encrypted_data = aes.encrypt(data,bit_length)
        print(encrypted_data)


        




    
    def _parse_algorithm(self,algorithm):
        try:
            name, size = algorithm.split('-')
            bit_length = int(size)
            print(name,size)
            if name.lower() != "aes" or bit_length not in {128,192,256}:
                raise ValueError
            
            return bit_length
        
        except ValueError:
            raise ValueError("Algorithm must be AES-128, AES-192, or AES-256")

            



    

encrypt = Encrypt.cli_args().run()

        


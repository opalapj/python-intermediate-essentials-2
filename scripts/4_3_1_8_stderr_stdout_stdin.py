import sys


# Never do this - those streams are opened and closed by interpreter:
# with sys.stderr as file_object:
#     pass


# def input(*args, **kwargs): # real signature unknown
#     """
#     Read a string from standard input.  The trailing newline is stripped.
inpt1 = input("Input from input() function: ")

# stdin is used for all interactive input (including calls to input());
# help(sys.stdin)  # Different class during running vs debugging.
print("Input read by sys.stdin file object: ", end="", flush=True)
# inpt = sys.stdin.read()  # Never ending input.
inpt2 = sys.stdin.readline()

print(f"{inpt1 =}")
print(f"{inpt2 =}")


# def print(self, *args, sep=' ', end='\n', file=None): # known special case of print
#     """
#     Prints the values to a stream, or to sys.stdout by default.
print("Output from print() function:")
print("Message.")
# print('Message.', end='')  # Exactly the same what is presented by sys.stdout & sys.stderr.

# stdout is used for the output of print() and expression statements and for the prompts of input();
print("Output wrote to sys.stdout file object:")
sys.stdout.write("Message.")  # Without '\n', which is added by print function.
print()

# The interpreter’s own prompts and its error messages go to stderr.
print("Error wrote to sys.stderr file object:")
sys.stderr.write("Error message.")  # Without '\n', which is added by print function.

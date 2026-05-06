prompt = "If you see this message, it means that the greeter module has been successfully imported. You can now use the functions defined in this module to greet people. For example, you can call the greet function with a name to receive a personalized greeting."
prompt += "\n\nHere's an example of how to use the greet function:\n\n"
prompt += "from greeter import greet\n\n"
prompt += "greet('Alice')\n\n"
prompt += "This will output: 'Hello, Alice! Welcome to the greeter module.'"
name = input(prompt + "Enter your name: ")
print(f"Hello, {name}! Welcome to the greeter module.")
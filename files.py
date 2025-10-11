# file = None
# try:
#   file = open("data.txt", "r")
#   print(file.read())
 
# except FileNotFoundError:
#   print("File not found")
# finally:
#   if file:   
#       file.close()

# with open('data.txt', 'w') as file:
#  file.write('Hello world\n')
#  file.write('Hello world again')

from my_file import greet
greet("James")

from my_file import welcome
welcome("James")

now = datetime.now()
print(now)

with open ("homework.txt" , "w") as file:
  file.write("This is my homework project in which I have to apply file operations that I learned in the class.")  
file.close()

with open ("homework.txt", "r") as file:
  data= file.readlines()
  print("Here are the words in this file broken down...")
  for line in data:
    word= line.split()
    print(word)    
file.close()
  
  
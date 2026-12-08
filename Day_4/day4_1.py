#while loop
i=0
while (i<=5):
    print(i)
    i=i+1
print("Done with the loop")

#while with else
i=-5
while (i>0):
    print(i)
    i=i-1
else:
    print("The given condition is false so the else condition runs")

#do-while loop
while True:
  number = int(input("Enter a positive number: "))
  print(number)
  if number > 0:
    print(number,"is positive")
    print("Loop Ends")
    break
  else:
    print("Please enter a positive number.")

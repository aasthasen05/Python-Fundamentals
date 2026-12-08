#continue
for i in range(1,12):
    if(i==10):
        print("CONTINUE - Skip the iteration only at value",i)  #next iteration occurs
        continue        
    print("5 X",i,"=",5*i,"\n")

#break
for i in range(1,12):
    if(i==10):
        print("BREAK - Stop the whole loop at value",i)  #next iteration doesnt occur
        break        
    print("5 X",i,"=",5*i)
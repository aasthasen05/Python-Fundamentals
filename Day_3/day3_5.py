import time
# clock=time.strftime("%H:%M:%S")
hr=int(time.strftime("%H"))
min=time.strftime("%M")
sec=time.strftime("%S")
newhr=hr
if(12<hr<24):
    newhr=hr/2
    print(newhr,":",min,":",sec,"PM")
    if(12<hr<17):
        print("Good Afternoon")
    elif(17<hr<20):
        print("Good Evening")
    else:
        print("Good Night")
elif(hr==00):
    print(hr+12,":",min,":",sec,"AM")
    print("Good Night")
else:
    print(hr,":",min,":",sec,"AM")
    print("Good Morning")
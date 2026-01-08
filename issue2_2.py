## voenkomat
age = int (input('введите возраст призывника: '))
hight = int (input ("введите рост призывника "))
learn = input ("призывник обучается? ")
children_number = int (input('введите количество детей: '))
if learn == "да":
     bool_learn = bool(0)
else:
     bool_learn = bool(1)
     

if ((bool_learn > 0) and (17 < age < 28) and (children_number < 244)):
     if (hight < 170):
       print ("в танкисты")
     elif (hight < 180):
       print ("на флот") 
     elif (hight < 200):
       print ('в десантники')
     else:
       print ("в другие войска")       
else:
     print ("непризывной")       
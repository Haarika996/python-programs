'''try:
    a=78
    b=0
    c=a/b
except ZeroDivisionException:
    print("dividing by zero")
else:
    print(c)
finally:
    print("program completed")'''

#value error
'''try:
    a=int("10")
except ValueError:
    print("give numbers only")
else:
    print(a)
finally:
    print("program completed")'''
    
#type error
'''try:
    a=12+"10"
except TypeError:
    print("give correct data types")
else:
    print(a)
finally:
    print("program completed")'''

#catch multiple exception
try:
    l=[90,"ten",40]
    a=l[0]+int(l[1])
except (ValueError,TypeError) as e:
    print("Error",e)
except IndexError:
    print("index out of range")

    

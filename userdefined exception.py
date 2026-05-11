class InvalidAgeError(Exception):
    def ___init___(self,age,msg="Age should be >=0 and <=150"):
        self.age=age
        self.msg=msg
        super().___init___(self.msg)
def set_age(age):
    if(age<0 or age>150):
        raise InvalidAgeError(e)
    else:
        print(age)
try:
    set_age(12)
except InvalidAgeError as e:
    print(e)


                   


# 2. Temperature Converter.


class weather :
    def __init__(self,celsius):
       self._celsius= celsius
    @property
    def fehrenheit(self):
        return(self._celsius * 9/5) + 32   
    @fehrenheit.setter
    def fehranheit(self,f=fehrenheit):
        self._celsius=(f-32) * 5/9

w = weather(25) 
print(w.fehrenheit)
w.fahrenheit = 98.6
print(w._celsius)

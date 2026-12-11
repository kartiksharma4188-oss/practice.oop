# 3. Car Speed Limiter



class car:
    def __init__(self,speed):
       self._speed= speed
    @property
    def car_speed(self):
        print(f"your speed know  {self._speed}")  
        return self._speed
    @car_speed.setter
    def car_speed(self,speed):
        if speed <0:
            print("speed negative is not valid")
        elif speed>180:
            print("over-speeding ! maximum limit 180")
        else:
            self._speed=speed

s=car(120)
s.car_speed=20
print(s.car_speed)
            

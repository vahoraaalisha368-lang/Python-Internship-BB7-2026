class Bird:
    def fly(self):
        print("Bird is flying")


class Airplane:
    def fly(self):
        print("Airplane is flying")


class Drone:
    def fly(self):
        print("Drone is flying")


def make_fly(obj):
    obj.fly()


make_fly(Bird())
make_fly(Airplane())
make_fly(Drone())
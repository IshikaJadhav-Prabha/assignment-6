class Device:
    def operate(self):
        print("Device is operating.")

class Camera(Device):
    def operate(self):
        print("Camera is capturing photos.")

class Phone(Device):
    def operate(self):
        print("Phone is making calls.")

class SmartPhone(Device):
    def operate(self):
        print("SmartPhone is calling, browsing and taking photos.")

# Runtime Polymorphism
devices = [Camera(), Phone(), SmartPhone()]

for d in devices:
    d.operate()
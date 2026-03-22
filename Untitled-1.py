import os

if __name__ =='__Main__' :
    print("welcome to the robospeaker18 created by jatin")
    x = input("enter waht you want me to speak")
    command = f"say {x}"
    os.system(command)
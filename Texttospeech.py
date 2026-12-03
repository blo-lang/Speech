#a program to convert text to speech
import pyttsx3 #python text to speech x3 = version 3
#initialize the engine
speaker=pyttsx3.init()
speaker.setProperty("rate",150)#speaking rate
speaker.setProperty("volume",1.0)
message=input("Type what you want the computer to say: ")
speaker.say(message)
#play the audio
speaker.runAndWait()
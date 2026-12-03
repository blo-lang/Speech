#speech to text
import speech_recognition as sr
#recognizer
recognizer=sr.Recognizer()
#access the microphone
with sr.Microphone() as source:
    print("Say something....")
    #listen to the user
    audio=recognizer.listen(source)
    try:
        #convert the speech into text
        text=recognizer.recognize_google(audio)
        print("You said: ",text)
    except:
        print("An error has occured")

'''try:
    a = 10
    b = "sdfghj"
    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")
except TypeError:
    print("Unsupported type")    
    else:'''
from gtts import gTTS
from playsound import playsound




from gtts import gTTS

text = "h"

audio = gTTS(text=text, lang='en')

audio.save("hello.mp3")
playsound("hello.mp3")




    































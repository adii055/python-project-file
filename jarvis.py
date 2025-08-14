import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia

# initialize recoginition and text-to-speech engine
listener =sr.Recognizer
engine =pyttsx3.init()

def talk(text):
    print("Jarvis:,text")
    engine.say(text)
    engnie.runAndWait()

def take_command():
    try:
        with sr.Microphone() as source:
            print("listening..")
            listener.adjust_for_ambient_noise(source)       #source passed here
            voice =listener.listen(source)
            command =listener.recognize_google(voice)
            command  =command.lower()

            if "jarvis" in command:
                command = command.replace("jarvis","").strip()
                return command

    except Exception as e:
        print("error:",e)
        return""


def run_jarvis():
    while True:
        command = take_command()
        if command =="":
            continue

        print(f"user:{command}")

        if "play" in command:
            song = command.replace("play","").strip()
            talk(f"playing{song}")
            pywhatkit.playonyt(song)

        elif "time" in command:
            time = datetime.datetime.now().strftime('I%:%M %p')
            talk(f"the current time is {time}")

        elif "date" in command:
            date = datetime.datetime.now(),strftime('%d %B %Y')
            talk(f"today's date is {date}")

        elif "how are you" in command:
            talk("i am doing great ! thank you for asking . how can i assist you today")

        elif "what is your name" in command:
            talk("i am jarvis your virtual assistant")

        elif "search for" in command:
            topic = command.replace("search for","").strip()
            talk(f"searching Google for{topic}")
            pywhatkit.search(topic)

        elif command in ["stop","exit","quit","bye"]:
            talk("goodbye! have a nice day.")
            break
        else:
            talk("i did't get it , please repeat it again")
run_jarvis()        
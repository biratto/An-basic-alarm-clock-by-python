import datetime
import winsound

def gettime():
    now= datetime.datetime.now()
    current_time=now.strftime("%H:%M")
    return current_time
def compare_time(alarm_time):
 current_time=gettime()
 if current_time == alarm_time:
    return True
 else:
    return False
def start_alarm():
   winsound.PlaySound(r"C:\alarm\Samsung alarm sound effect.wav", winsound.SND_FILENAME|winsound.SND_ASYNC)

def stop_alarm():
   winsound.PlaySound(None,winsound.SND_PURGE)

    
   
 
import new
import customtkinter


alarm_time=""

def set_alarm():
    global alarm_time
    alarm_time = time_entry.get()
    status_label.configure(text=f"Alarm set for {alarm_time}")


def check_alarm():
    global alarm_time
    if alarm_time !="" and new.compare_time(alarm_time):
        status_label.configure(text="Wake up!")
        new.start_alarm()       
    
    app.after(1000,check_alarm)


app=customtkinter.CTk()
app.title("Alarm Clock")
app.geometry("500x600")

title_label=customtkinter.CTkLabel(app,text=("Alarm Clock"))
title_label.pack(pady=10)


time_entry=customtkinter.CTkEntry(app,placeholder_text="Enter time like 22:43")
time_entry.pack(pady=10)



set_button=customtkinter.CTkButton(app,text="Set the alarm", command=set_alarm)
set_button.pack(pady=10)

status_label=customtkinter.CTkLabel(app,text="No alarm set")
status_label.pack(pady=10)

check_alarm()

app.mainloop()
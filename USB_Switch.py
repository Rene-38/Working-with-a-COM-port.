from tkinter import *
import serial
import time

def switch_on_off():
    global port_number, time_switch, baudrate_comport
    port_number = txt_port_number.get()
    time_switch = int(txt_time_switch.get())/1000  # 0.03 = 30мсек
    baudrate_comport = 9600
    ser = serial.Serial('COM'+str(port_number), baudrate_comport)
    ser.write(b"\xA0\x01\x01\xA2")
    time.sleep(time_switch)
    ser.write(b"\xA0\x01\x00\xA1")
    ser.close()

wnd=Tk()
wnd.title("USB Switch")
wnd.geometry("250x200")
wnd.resizable(False, False)

lbl_port_number=Label(master=wnd, text="Com port number")
lbl_port_number.configure(font=("Arial", 10, "normal"))
lbl_port_number.place(x=60, y=20)

txt_port_number=Entry(master=wnd, width=2)
txt_port_number.configure(font=("Arial", 10, "normal"))
txt_port_number.place(x=40, y=20)

lbl_time_switch=Label(master=wnd, text="Time switch (msek)")
lbl_time_switch.configure(font=("Arial", 10, "normal"))
lbl_time_switch.place(x=70, y=50)

txt_time_switch=Entry(master=wnd, width=3)
txt_time_switch.configure(font=("Arial", 10, "normal"))
txt_time_switch.place(x=40, y=50)


btn_switch=Button(master=wnd, text="On/Off")
btn_switch.configure(font=("Arial", 13, "bold"))
btn_switch.configure(command=switch_on_off)
btn_switch.place(x=40, y=100,width=100, height=30)

btn_close=Button(wnd, text="Close", font=("Arial", 13, "bold"), command=wnd.destroy)
btn_close.place(x=40, y=140,width=100, height=30)

wnd.mainloop()

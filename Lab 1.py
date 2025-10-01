#!/usr/bin/env python3

# -*- coding: utf-8 -*-
"""
Simple example of reading serial data from an Arduino
"""
import numpy as np
import serial
# try to find a serial port, this may need to be changed on Windows
# make sure to close Serial Monitor/Plotter in Arduino
port_ok = False
for i in range(0,5):
    try:
        port_name = "COM5"
        print(port_name)
        ser = serial.Serial(port_name,9600)
        print("Opened port "+port_name)
        port_ok = True
        break
    except serial.SerialException:
        pass
if (not(port_ok)):
    raise Exception("Failed to open port")

def Resistance_calc (R,pieces):
    for i in range(len(pieces)):
        adc = int(pieces[i])
        RT = R/((1023/adc)-1)
        return(RT)
def Temp_calc (T0,B,RT,R0):
    T = (1/(1/T0 +(1/B)*(np.log((RT/R0))))) -272.15
    print(T)
for i in range(10):
    line = str(ser.readline()); # read line from serial port
    line = line[2:-5] #eliminate trailing b' and \r\9
    pieces = line.split(','); # split by comma
    print(pieces)
    RT = Resistance_calc(10000,pieces)
    print(RT)
    Temp_calc(298.15,4500,RT,10000)
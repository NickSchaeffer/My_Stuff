from numpy import floor

def JulianDateCalculator (Y,M,D,UT):
    J0 = 367*Y - floor((7*(Y+floor((M+9)/12)))/4) + floor((275*M)/9) + D + 1721013.5
    JD = J0 + (UT/24)
    return JD

    
JD = JulianDateCalculator(2000,1,1,12)
print(JD)


def LSTcalc (Y,M,D,UT,LONG):
    J0 = JulianDateCalculator(Y,M,D,UT)
    J2000 = JulianDateCalculator(2000,1,1,12)
    T0 = (J0-J2000)/(36525)
    thetaG0 = (100.4606184 + 36000.77004*T0+0.000387933*(T0**2) -2.58e-8 *(T0**3))
    thetaG0norm = ((thetaG0 % 360) +360) % 360
    thetaG = thetaG0norm + 360.98564724*(UT/24)
    theta = thetaG + LONG
    thetanorm = ((theta % 360) +360) % 360
    return thetanorm

LST_AUS = LSTcalc(2007,12,21,10,144.58)
print(LST_AUS)

LST_SLO = LSTcalc(2025,7,4,12.50611111111, 105.653)
print (LST_SLO)

LST_NOW = LSTcalc(2025,9,30,19, 105.653)
print(LST_NOW)
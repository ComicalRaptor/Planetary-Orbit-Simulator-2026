import numpy as np
import math as eq
import matplotlib.pyplot as mpl
import matplotlib.animation as ani
from matplotlib.animation import FuncAnimation as fa

# The following helps to simplify the code!
pi = eq.pi
sqrt = np.sqrt
cbrt = np.cbrt

# This will allow for variations of answers for the yes/no questions asked of the user
confirmations = ["yes", "y", "Yes", "Y"]
denials = ["no", "n", "No", "N"]

# Wanted to try making reuseable short form for print statements
def conf():
    return print("Understood")

def err():
    return print("Your input was not understood")

# Will check if an input contains characters and if it does, repeat the question
def ChrChk(y):
    while True:
        x = input(f"{y}")
        if x.isalpha():
            err()
        else:
            break
    return x

# Same as last but for digits
def NumChk(y):
    while True:
        x = input(f"{y}")
        if x.isdigit():
            err()
        elif x.isdecimal():
            err()
        else:
            break
    return x

# Same but checks for confirmations or denials
def que(y):
    while True:
        x = input(f"{y}")
        if x in confirmations:
            break
        elif x in denials:
            break
        else:
            err()
    return x

# Explain to User
print("This program will take your inputs and, if everything goes well, whip up an animation of a planet orbiting around a star.")
print("There will also be a number of plots saved for you to open as you please.")
print("This program will also tell you the speed range your object must move in order to keep its orbit.")

# Variables
G = 6.6743 * 10**(-11) # Gravitational Constant
solM = 1.988 * 10**30 # Solar Mass in kg
M = float(ChrChk("Enter a Mass in Solar Masses:\t")) * solM # Mass of object at the center of gravity
earm = 5.9722 * 10**24 # Earthen Mass in kg
m = float(ChrChk("Enter a Mass in Earthen Masses:\t")) * earm # Mass of orbiting object
AU = 149597871 #AU to km conversion

ques1 = que("Is the Orbit circular?\t")

if ques1 in confirmations:
    conf()
    R = float(ChrChk("In AU's, how far are the objects from eachother?\t")) * AU # radius from orbit source

elif ques1 in denials:
    conf()
    R = float(ChrChk("In AU's, how far are the objects from eachother?\t")) * AU # radius from orbit source
    a = float(ChrChk("In AU's, What is the orbiting objects semi-major axis?\t")) * AU # Semi-Major Axis
    b = float(ChrChk("In AU's, What is the orbiting objects semi-minor axis?\t")) * AU # Semi-Minor Axis, this will be used for animation not calculation

u = G * (M + m) # Standard Gravitational Parameter
gM = G * M # Gravity of mass M
gm = G * m # Gravity of mass m

ques2 = que("Do you want extra details (density, volume, etc.)?\t")

if ques2 in confirmations:
    conf()
    # this variables are mainly for fun
    rM = float(ChrChk("In Kilometers, What is the radius of the Orbited Object?\t")) # radius of mass M object
    rm = float(ChrChk("In Kilometers, What is the radius of the Orbiting Object?\t")) # radius of mass m object

elif ques2 in denials:
    conf()
print("Moving on to calculations.")

# Functions
def cov(R, M): # Circular Orbital Velocity Calculation
    v = sqrt((G * M) / R)
    return v

def eov(R, a, u): # Elliptical Orbital Velocity Calculation
    v = sqrt(u * ((2 / R) - (1 / a)))
    return v

def ev(v): # Escape Velocity Calculation
    e = sqrt(2) * v
    return e

def op(a, u): # Orbital Period Calculation, if circular "a" should be able to be replaced with "r"
    T = 2 * pi * sqrt(a**3 / u)
    return T

# Calculations
# Calculate the correct Velocity
if ques1 in confirmations:
    v = cov(R, M)
elif ques1 in denials:
    v = eov(R, a, u)

e = ev(v) # Calculate the Escape Velocity

# Calculate the correct Period
if ques1 in confirmations:
    T = op(R,u)
elif ques1 in denials:
    T = op(a,u)

if ques2 in confirmations:
    VM = (4 * pi * rM**3) / 3 # Volume of mass M object
    Vm = (4 * pi * rm**3) / 3 # Volume of mass M object
    dM = M / VM # Density of mass M object
    dm = m / Vm # Density of mass M object

print("Completed Calculations, moving on to plot creations")

# Animations


# Static Plots


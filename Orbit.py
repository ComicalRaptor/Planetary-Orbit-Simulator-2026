import numpy as np
import math as eq
import matplotlib.pyplot as plt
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
G = 6.6743 * 10**(-11) # Gravitational Constant (m**3)/(kg·s**2)
solM = 1.988 * 10**30 # Solar Mass in kg
M = float(ChrChk("Enter a Mass in Solar Masses:\t")) * solM # Mass of object at the center of gravity
earm = 5.9722 * 10**24 # Earthen Mass in kg
m = float(ChrChk("Enter a Mass in Earthen Masses:\t")) * earm # Mass of orbiting object
AU = 149597871 * 1000 #AU to m conversion

ques1 = que("Is the Orbit circular?\t")

if ques1 in confirmations:
    conf()
    R = float(ChrChk("In AU's, how far are the objects from eachother?\t")) * AU # radius from orbit source

elif ques1 in denials:
    conf()
    a = float(ChrChk("In AU's, What is the orbiting objects semi-major axis?\t")) * AU # Semi-Major Axis
    b = float(ChrChk("In AU's, What is the orbiting objects semi-minor axis?\t")) * AU # Semi-Minor Axis, this will be used for animation not calculation
    c = float(ChrChk("In AU's, What is the closest the orbiting object gets to the orbited object?\t")) * AU # Semi-Minor Axis, this will be used for animation not calculation

ques2 = que("Do you want extra details (density, volume, etc.)?\t")

if ques2 in confirmations:
    conf()
    # this variables are mainly for fun
    solr = 695700 * 1000 # Solar Radii in km
    earr = 6371 * 1000 # Earth's Radii in km
    rM = float(ChrChk("In Solar radii, What is the radius of the Orbited Object?\t")) * solr # radius of mass M object
    rm = float(ChrChk("In Earth radii, What is the radius of the Orbiting Object?\t")) * earr # radius of mass m object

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

def star(x):
    if 0.08 <= x <= 0.45:
        y = "red"
    elif 0.45 < x <= 0.8:
        y = "orange"
    elif 0.8 < x <= 1.04:
        y = "yellow"
    elif 1.04 < x <= 1.4:
        y = "white"
    elif 1.4 < x <= 2.1:
        y = "#CCFFFF"
    elif 2.1 < x <= 16:
        y = "#B5B6FF"
    elif x >= 16:
        y = "#8F83FF"
    return y

# Calculations
SM = M / solM
Em = m / earm
if ques1 in confirmations:
    RAU = (R / AU)
elif ques1 in denials:
    f = (2 * a) - c
    aAU = (a / AU)
    bAU = (b / AU)
    cAU = (c / AU)
    fAU = (f / AU)
u = G * (M + m) # Standard Gravitational Parameter


# Calculate the correct Velocity in km/s
if ques1 in confirmations:
    v = cov(R, M) / 1000
    e = ev(v) # Calculate the Escape Velocity in km/s
elif ques1 in denials:
    vc = eov(c, a, u) / 1000
    vf = eov(f, a, u) / 1000
    ec = ev(vc) # Calculate the close Escape Velocity in km/s
    ef = ev(vf)# Calculate the far Escape Velocity in km/s

# Calculate the correct Period
if ques1 in confirmations:
    T = op(R,u)
elif ques1 in denials:
    T = op(a,u)

if T <= 60:
    Tw = f"{T} secs" # this would mean orbit period is in seconds
elif 60 < T <= 3600:
    Tw = f"{T / 60} mins" # this would mean orbit period is in minutes
elif 3600 < T <= 86400:
    Tw = f"{T / 3600} hrs" # this would mean orbit period is in hours
elif 86400 < T <= 31536000:
    Tw = f"{T / 86400} days" # this would mean orbit period is in days
elif T >= 31536000:
    Tw = f"{T / 31536000} yrs" # this would mean orbit period is in years

if ques2 in confirmations:
    VM = (4 * pi * (rM/1000)**3) / 3 # Volume of mass M object
    Vm = (4 * pi * (rm/1000)**3) / 3 # Volume of mass M object
    solV = (4 * pi * (solr/1000)**3) / 3 #1.412 * 10**18
    earV = (4 * pi * (earr/1000)**3) / 3 #1.08321 * 10**12
    dM = M / VM # Density of mass M object
    dm = m / Vm # Density of mass M object
    gM = ((G * M) / rM**2) # Gravity of mass M in km/s^2
    gm = (G * m) / rm**2 # Gravity of mass m in km/s^2
    sr = rM / solr # orbited's radius in solar radii
    sV = VM / solV # orbited's Volume in solar Volumes
    sd = SM / sV # orbited's Density in solar Densities
    er = rm / earr # orbiter's radius in Earth radii
    eV = Vm / earV # orbiter's Volume in Earth Volumes
    ed = Em / eV # orbiter's Density in Earth Densities

print("Completed Calculations, moving on to plot creations...\nThis may take a while...")

# Animations
plt.style.use('dark_background')

n_points = 360
theta = np.linspace(0, 2 * pi, n_points)

if ques1 in confirmations:
    x = RAU * np.sin(theta)
    y = RAU * np.cos(theta)
    dist = RAU + 1
elif ques1 in denials:
    k = aAU - cAU
    x = aAU * np.sin(theta) - k
    y = bAU * np.cos(theta)
    dist = fAU + 1

fig, ax = plt.subplots(figsize=(7, 7))
ax.set_xlim(-dist, dist)
ax.set_ylim(-dist, dist)
ax.set_xlabel("Distance in AU's")
orbiter, = ax.plot([], [], 'b.', markersize=15)
ax.plot(0, 0, 'X', markersize=5, color=star(SM), label = "Orbited Object (Most likely a Star)")
ax.plot(x, y, 'b-', label = "Orbiting Object (Most likely a Planet)")
plt.grid(True, lw=0.3)

def animate(i):
    orbiter.set_data([x[i]], [y[i]])
    return orbiter

ani = fa(fig, animate, frames=n_points, interval=200, repeat=False)
plt.legend()
#ani.save("Orbit.gif", writer='pillow', fps=30)

print("Animation made and saved...")

# Extra Info into Document
with open("Orbit_Details.txt", "w") as f:
    if ques2 in confirmations: # Detailed info if asked for
        f.write("\t\t\tOrbited Object\n")
        f.write(f"Mass:\t{SM} M☉\n")
        f.write(f"Radius:\t{sr} R☉\n")
        f.write(f"Gravity:\t{gM} Km/s\u00b2\n")
        f.write(f"Volume:\t{sV} V☉\n")
        f.write(f"Density:\t{sd} d☉\n")
        f.write("\t\t\tOrbiting Object\n")
        f.write(f"Mass:\t{Em} M🜨\n")
        f.write(f"Radius:\t{er} R🜨\n")
        f.write(f"Gravity:\t{gm} km/s\u00b2\n")
        f.write(f"Volume:\t{eV} V🜨\n")
        f.write(f"Density:\t{ed} d🜨\n")
    elif ques2 in denials: # Standard info if not asked for
        f.write("\t\t\tOrbiting Values\n")
    if ques1 in confirmations: # Cicular orbit info
        f.write(f"Orbital Radius:\t{RAU} AU\n")
        f.write(f"Orbital Velocity:\t{v} km/s\n")
        f.write(f"Orbital Period:\t{Tw}\n")
        f.write(f"Escape Velocity:\t{e} km/s\n")
    elif ques1 in denials: # Elliptical orbit info
        f.write(f"Closest Point:\t{cAU} AU\n")
        f.write(f"Farthest Point:\t{fAU} AU\n")
        f.write(f"Closest Point Velocity:\t{vc} km/s\n")
        f.write(f"Farthest Point Velocity:\t{vf} km/s\n")
        f.write(f"Orbital Period:\t{Tw}\n")
        f.write(f"Closest Point Escape Velocity:\t{ec} km/s\n")
        f.write(f"Farthest Point Escape Velocity:\t{ef} km/s\n")

print("Information Text Document made and saved...")
print("All operations done!\nPlease check saves for created documents!")
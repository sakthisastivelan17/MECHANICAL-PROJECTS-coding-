# physics calculator calculates
# velocity, acceleration, momentum and force calculations.



def velocity():

    displacement = float(input('\nenter the displacement(m):'))
    time_taken = float(input('time taken(sec):'))

    velocity = displacement/time_taken
    print(f'\nVelocity = {round(velocity,2)} (m/s)')

def acceleration():

    intial_velocity = float(input('\nenter the intial velocity(m/s):'))
    final_velocity = float(input('enter the final velocity(m/s):')) 
    time_taken = float(input('time taken(sec):'))

    acceleration = final_velocity - intial_velocity / time_taken
    print(f'\nAccleration = {round(acceleration,2)} m/s\u00b2')

def momentum():

    mass = float(input('\nenter the mass(kg):'))
    velocity = float(input('enter the velocity(m/s):'))

    momentum = mass * velocity
    print(f'\nMomentum = {round(momentum,2)} (kg)')

def force():

    mass = float(input('\nenter the mass(kg):'))
    acceleration = float(input('enter the acceleration (m/s\u00b2):'))

    force = mass * acceleration
    print(f'\n force = {round(force,2)} N')


print('Options')
print('=> Calculate velocity')
print('=> Calculate acceleration')
print('=> Calculate momentum')
print('=> Calculate force\n')

calculate = input('enter the option:').lower().strip()

if calculate == 'velocity':
    velocity()

elif calculate == 'acceleration': 
    acceleration()

elif calculate == 'momentum':
    momentum()

elif calculate == 'force':
    force()

else:
    print('Invalid input')















     

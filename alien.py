alien_0 = {'x position': 0, 'y_position': 25, 'speed': 'fast', 'points': 5}
print(f'The alien points value is: {alien_0["points"]}')

del alien_0['points']
#print(alien_0['points']); running it to confirm that the key has been deleted.
print(f"Alien dictionary: {alien_0}")
print(f"Original position: {alien_0['x position']}")

# Move the alien to the right.
# Determine how far to move the alien based on its current speed.
if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:    # This must be a fast alien.
    x_increment = 3

# The new position is the old position plus the increment.
alien_0['x position'] += x_increment
print(f"New position: {alien_0['x position']}")

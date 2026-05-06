alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}
aliens = [alien_0, alien_1, alien_2]
for alien in aliens:    
    print(alien)

# Make an empty list for storing aliens.
aliens = []

# Make 30 green aliens.
for alien_number in range(30):
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

# Show the first 5 aliens.
for alien in aliens[:5]:   
     print(alien)
print("...")

# Show how many aliens have been created.
print(f"Total number of aliens: {len(aliens)}")

#change the first three aliens to yellow, medium speed, and 10 points.
for alien in aliens[:3]:
    if alien['color'] == 'green':    
        alien['color'] = 'yellow'
        alien['points'] = 10
        alien['speed'] = 'medium'
    elif alien['color'] == 'yellow':    
        alien['color'] = 'red'
        alien['points'] = 15
        alien['speed'] = 'fast'
print(aliens[:5])
# Show the first 5 aliens.
for alien in aliens[:5]:    
    print(alien)
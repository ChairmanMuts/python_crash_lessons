def city_country(name_of_city, country_of_city):
    """Return Country's name and city well formatted."""
    country_city = {"city": name_of_city, "country": country_of_city}
    return country_city
city = city_country("santiago", "chile")
print(city)

def make_album(artist_name, album_title, songs=None):
    """Builds a dictionary that describes a music album"""
    album = {"name": artist_name.title(), "title": album_title.title()}
    if songs is not None:
        album["songs"] = songs
    return album
#music = make_album("eddie kenzo", "mbilo mbilo", 3)
#music1 = make_album("good lyf", "nakeesa", 14)
#music2 = make_album("lydia jazmine", "sawa sawa")
#print(music)
#print(music1)
#print(music2)

while True:
    artist_name = input("\nEnter the artist's name or q to quit: ")
    if artist_name == 'q':
        break
    album_title = input("Enter the album title or q to quit: ")
    if album_title == 'q':
        break
    songs = input("Enter the number of songs or enter q to quit: ")
    if songs == 'q':
        break
    music = make_album(artist_name, album_title, songs)
    print(f"\n{music}")
    


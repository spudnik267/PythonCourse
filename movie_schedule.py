current_movies = {'The Grinch': '11:00am',
                  'Rudolph': '1:00pm',
                  'Frosty': '3:00pm',
                  'Christmas Vacation': '5:00pm'}

print("We're showing the following movies:")
for key in current_movies:
    print(key)

movie = input("Which movie do you want the showtime for?\n")

showtime = current_movies.get(movie)

if showtime:
    print(f"{movie} is playing at {showtime}.")
else:
    print(f"Sorry, we are not showing {movie}.")
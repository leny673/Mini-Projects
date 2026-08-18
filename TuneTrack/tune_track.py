# OOP Playlist - Create and manage a playlist of songs with persistent storage
import pickle, os

# Function to sava data from file
def saveData(dObj):
    try:
        # Open file in binary write mode (wb); 'with' ensures file is closed automatically
        with open("tune_track_data.txt", "wb") as fPickle:
            # Serialize and save the data object (dObj) to file
            pickle.dump(dObj, fPickle)
    except Exception as e:
        print(f"Error saving data: {e}")
# Function to load data from file
def loadData():
    # Check if the file exists in the current directory
    if os.path.exists("tune_track_data.txt"):
        try:
            # If file exists, open in binary read mode (rb)
            with open("tune_track_data.txt", "rb") as fPickle:
                # Deserialize and return the loaded data from file
                return pickle.load(fPickle)
        except (EOFError, pickle.UnpicklingError) as e:
            print(f"Error loading data: {e}")
    # If the file doesn't exist, return an empty list to start with
    return []

# Class representing a Song with title, artist, year, and rating attributes
class Song:
    def __init__(self, title, artist, year, rating):
        self.title = title
        self.artist = artist
        self.year = year
        self.rating = rating
    # String representation of Song object
    def __str__(self):
        return (f"'{self.title}' by {self.artist} "
                f"• {self.year} • {self.rating}/5")
    # Update the rating of a song and save the updated playlist
    def update_rating(self, newRating):
        self.rating = newRating

# Class representing the Playlist, managing song actions
class Playlist:
    # Load songs from file or initialize with empty list
    def __init__(self):
        self.songs = loadData()
    # Display all songs in the playlist with their details
    def view_songs(self):
        if len(self.songs) == 0:
            return print("\nNo songs found! Add a song to create your playlist.\n")
        print("\nSongs in the Playlist:")
        # Enumerate to show song numbers
        for i, song in enumerate(self.songs, start=1):
            print(f"{i}. {song}")
        print()
    # Add a new song to the playlist and save the updated playlist to file
    def add_song(self, song):
        self.songs.append(song)
        saveData(self.songs)
    # Remove a song from the playlist and save changes
    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            saveData(self.songs)
        else:
            print(f"{song} is not in playlist.")

# Initialize the playlist instance
playlist = Playlist()
print("*"*80)
print("*", "Welcome to TuneTrack!".center(76), "*")
print("*"*80)

# Main program loop
try:
    while True:
        # Display menu options for user actions
        print("Menu options:")
        print("1. View Songs")
        print("2. Add a Song")
        print("3. Remove a Song")
        print("4. Update a Song's Rating")
        print("5. Quit")
        # Get user input for menu choice
        choice = input("\nEnter your choice: ")

        # View all songs in the playlist
        if choice == "1":
            playlist.view_songs()

        # Add a new song to the playlist
        elif choice == "2":
            # Prompt for title and artist
            title = input("Enter the song title: ")
            artist = input("Enter the artist: ")
            # Prompt and validate the year
            while True:
                try:
                    year = input("Enter the release year (1700-2024): ")
                    year = int(year)
                    if 1700 <= year <= 2024:
                        break
                    else:
                        raise ValueError
                except ValueError:
                    print("Please enter a valid year (1700-2024).")
            # Prompt and validate the rating
            while True:
                try:
                    rating = input("Please rate the song (1-5): ")
                    rating = int(rating)
                    if 1 <= rating <= 5:
                        break
                    else:
                        raise ValueError
                except ValueError:
                    print("Please enter a valid rating (1-5).")

            # Create the song object and add it to the playlist
            new_song = Song(title, artist, year, rating)
            playlist.add_song(new_song)
            print(f"'{title}' by {artist} has been added to the playlist.\n")

        # Remove a song from the playlist
        elif choice == "3":
            if len(playlist.songs) == 0:
                print("\nNo songs in the playlist to remove!\n")
            else:
                # Show song list for reference
                playlist.view_songs()
                try:
                    # Get song index to remove
                    song_index = int(input("Enter the number of the song to remove: ")) - 1
                    if 0 <= song_index < len(playlist.songs):
                        removed_song = playlist.songs[song_index]
                        confirm = input(f"Are you sure you want to remove '{removed_song.title}' "
                                        f"by {removed_song.artist}? (yes/no): ").lower()
                        if confirm == 'yes':
                            playlist.remove_song(removed_song)
                            print(f"'{removed_song.title}' by {removed_song.artist} "
                                  f"has been removed from the playlist.\n")
                        else:
                            print("No song removed.\n")
                    else:
                        print("Invalid song number. No song removed.\n")
                except ValueError:
                    print("Please enter a valid song number.")

        # Update the rating of a song in the playlist
        elif choice == "4":
            if len(playlist.songs) == 0:
                print("\nNo songs in the playlist to update its rating!\n")
            else:
                # Show song list for reference
                playlist.view_songs()
                try:
                    # Get song index to update
                    song_index = int(input("Enter the song number to update its rating: ")) - 1
                    if 0 <= song_index < len(playlist.songs):
                        new_rating = int(input("Enter the new rating (1-5): "))
                        if 1 <= new_rating <= 5:
                            playlist.songs[song_index].update_rating(new_rating)
                            print(f"The rating for '{playlist.songs[song_index].title}' "
                                  f"has been updated to {new_rating}.\n")
                            # Save the updated playlist to file
                            saveData(playlist.songs)
                        else:
                            print("Invalid rating range. No rating updated.\n")
                    else:
                        print("Invalid song number. No rating updated.\n")
                except ValueError:
                    print("Please enter a valid song number.")

        # Quit the program
        elif choice == "5":
            print("Goodbye!")
            break
        # Handle invalid menu choice
        else:
             print("Invalid choice. Please select a valid option.\n")
# Handle program interruption
except KeyboardInterrupt:
    print("\n\nProgram interrupted. Goodbye.")
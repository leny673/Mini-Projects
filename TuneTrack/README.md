# TuneTrack

**TuneTrack** (`tune_track.py`) is a console based playlist manager written in Python. Users can build and manage a personal music library with persistent storage. In other words, songs are saved between sessions and automatically reloaded when the program starts.

---

## Features

- View all songs in your playlist with their details
- Add songs with a title, artist, release year, and personal rating
- Remove songs from the playlist with a confirmation prompt
- Update the rating of any song already in the playlist
- **Persistent storage**: playlist data is saved to a local file using Python's `pickle` module and reloaded automatically on the next run

This program demonstrates concepts such as classes, object-oriented design, file I/O with serialization, input validation, and structured error handling.

![TuneTrack Screenshot/GIF](../_media/tunetrack.gif)

---

## Future Plans

- **Search & Filter:** Look up songs by title, artist, or year
- **Sort Options:** Sort the playlist by rating, year, or artist name
- **Multiple Playlists:** Create and switch between different playlists
- **Export Playlist:** Save the playlist to a readable format such as CSV or plain text
- **GUI Interface:** Use Tkinter to build a graphical version of TuneTrack

---

## Requirements

Before running the programs, ensure the following:

1. **Python 3.x** is installed.
2. Install Python’s standard library: `pickle`, `os`

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-projects/TuneTrack
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python tune_track.py
    ```
- **macOS / Linux:**
    ```bash
    python3 tune_track.py
    ```

> **Note:** A file named `tune_track_data.txt` will be created automatically in the same folder to store your playlist data. **Do not delete** it if you want your songs to load between sessions.
# SpaceTop - ISS-Viewer for the Terminal
Follow the ISS on it's way around the world directly from your terminal.

![](preview.png)

## Features
- ASCII World Map
- ISS Position
- Currently overflown country
- Altitude and Velocity
- ISS-Crew
- Time in Space
- Mission-Patch

## Installation

### From Source
Clone the Repository
```console
git clone https://github.com/whiskeyZZ/spacetop.git
cd spacetop
```
Create a virtual environment
```console
python -m venv venv
```
Install the dependencies
```console
pip install -r requirements.txt                           
```

## Start
Start the application
```console
python spacetop.py
```

> [!NOTE]
> The distro you use must support emojis and special Unicode characters.

## Known Issues
- In kitty, the borders of the widgets containing emojis and special Unicode characters are displayed incorrectly
- Depending on the terminal emulator you're using, a “transparent strip” may appear next to the mission patch
> [!NOTE]
> If you know how to fix this issues feel free to make a pull request!

<h1 align="center" style="font-weight: bold;">SEUM-Stats Online 💻</h1>

<p align="center">
<a href="#technologies">Technologies</a>
<a href="#started">Getting Started</a>

 
</p>


<p align="center">SSO is a Python application that acts as a real-time overlay for the game 🕹️ SEUM: Speedrunners from Hell.
It automatically detects, displays, and sends players' new records by reading directly from the game files.</p>


<h2 id="layout">🎨 Layout</h2>

<div align="center">

**Logo:**

<img src="https://raw.githubusercontent.com/KSH-Soft/SSO---SEUM-Stats-Online/refs/heads/main/gui.PNG" alt="GUI1" width="400px">  <img src="https://raw.githubusercontent.com/KSH-Soft/SSO---SEUM-Stats-Online/refs/heads/main/gui2.PNG" alt="GUI2" width="200px">

**GUI:**

<img src="https://raw.githubusercontent.com/KSH-Soft/SSO---SEUM-Stats-Online/refs/heads/main/gui3.PNG" alt="web" width="600px"> <img src="https://raw.githubusercontent.com/KSH-Soft/SSO---SEUM-Stats-Online/refs/heads/main/gui5.PNG" alt="web" width="600px">
<img src="https://raw.githubusercontent.com/KSH-Soft/SSO---SEUM-Stats-Online/refs/heads/main/gui5.PNG" alt="web" width="600px">

</div>

<h2 id="technologies">💻 Technologies</h2>

- Python 3.13 (Spyder 6 IDE)
- PyQt5
- PyInstaller

<h2 id="started">🚀 Getting started</h2>

**Currently, the application does:**
- Monitor the game's leaderboards.ini and achievements.ini files.
- Automatically detect new times/records added by the player.
- Identify the best, second best, and last score added.
- Convert scores from raw format (milliseconds) to readable format.
- Dynamically manage files even when the game modifies them live.
- Prevent crashes related to duplicates in .ini files.
- Send detected records to a server (HTTP API) for recording.
- Translated with DeepL.com (free version)

<h3>Prerequisites</h3>

Here you list all prerequisites necessary for running your project. For example:

- Windows

<h3>Starting</h3>

- launch the .exe


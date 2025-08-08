# 🎵 YouTube Music Terminal Client

A beautiful, text-based YouTube Music client for the terminal with colorful animations and Google account integration.

## ✨ Features

- 🔍 **Search Music** - Find your favorite songs and artists
- 🎨 **Colorful Interface** - Beautiful terminal UI with colors and emojis  
- ⚡ **Animated Loading** - Smooth loading spinners and progress indicators
- 🎵 **Playback Animation** - Visual music playback with animated bars
- 🔐 **Google Account Login** - Authenticate with your YouTube Music account
- 📱 **Cross-Platform** - Works on Windows, macOS, and Linux

## 🚀 Installation

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd youtube-music-terminal
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python main.py
   ```

## 🔧 Setup Authentication

### Option 1: Full Authentication (Recommended)
1. Run: `ytmusicapi auth`
2. Follow the browser instructions to authenticate
3. This creates an authentication file for full access

### Option 2: Basic Access
- Choose "y" when prompted for basic access
- Limited features but no authentication required

## 🎮 Usage

1. **Search Music**: Enter option `1` and search for songs
2. **Select Track**: Choose a number to "play" the track
3. **Enjoy Animations**: Watch the beautiful terminal animations
4. **Stop Playback**: Press `Ctrl+C` during playback

## 📁 Project Structure

```
youtube-music-terminal/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── ytmusic_auth.json   # Authentication file (created after setup)
```

## 🛠 Technical Details

- **Language**: Python 3.7+
- **API**: YouTube Music API via ytmusicapi
- **UI**: Colorama for terminal colors
- **Animation**: Custom threading-based loaders

## 🎯 Future Features

- 📋 Playlist management
- 📈 Trending music discovery  
- ⚙️ User preferences and settings
- 🔊 Actual audio playback integration
- 💾 Local cache for faster loading

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

**Made with ❤️ for music lovers who live in the terminal!**

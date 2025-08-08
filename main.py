#!/usr/bin/env python3
"""
YouTube Music Terminal Client
A text-based YouTube Music player with Google account integration
"""

import os
import sys
import time
import threading
import json
from typing import Dict, List, Optional
from dataclasses import dataclass

try:
    import requests
    import colorama
    from colorama import Fore, Back, Style
    from ytmusicapi import YTMusic
except ImportError as e:
    print(f"Missing required packages. Please install with:")
    print("pip install -r requirements.txt")
    sys.exit(1)

colorama.init()

@dataclass
class Track:
    """Data class for music tracks"""
    title: str
    artist: str
    duration: str
    video_id: str
    thumbnail: Optional[str] = None

class AnimatedLoader:
    """Animated loading spinner for terminal"""
    def __init__(self, message="Loading"):
        self.message = message
        self.running = False
        self.thread = None
        
    def start(self):
        """Start the loading animation"""
        self.running = True
        self.thread = threading.Thread(target=self._animate)
        self.thread.daemon = True
        self.thread.start()
        
    def stop(self):
        """Stop the loading animation"""
        self.running = False
        if self.thread:
            self.thread.join()
        print("\r" + " " * 50 + "\r", end="", flush=True)
        
    def _animate(self):
        """Internal animation loop"""
        chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
        i = 0
        while self.running:
            print(f"\r{Fore.CYAN}{chars[i % len(chars)]} {self.message}...{Style.RESET_ALL}", 
                  end="", flush=True)
            time.sleep(0.1)
            i += 1

class YouTubeMusicClient:
    """Main YouTube Music client class"""
    
    def __init__(self):
        self.ytmusic = None
        self.current_track = None
        self.playlist = []
        self.current_index = 0
        self.is_playing = False
        
    def authenticate(self):
        """Set up YouTube Music authentication"""
        print(f"{Fore.YELLOW}🎵 YouTube Music Terminal Client{Style.RESET_ALL}")
        print(f"{Fore.BLUE}{'='*50}{Style.RESET_ALL}")
        
        # Check if auth file exists
        auth_file = "ytmusic_auth.json"
        if os.path.exists(auth_file):
            try:
                loader = AnimatedLoader("Authenticating with existing credentials")
                loader.start()
                self.ytmusic = YTMusic(auth_file)
                loader.stop()
                print(f"{Fore.GREEN}✓ Successfully authenticated!{Style.RESET_ALL}")
                return True
            except Exception as e:
                loader.stop()
                print(f"{Fore.RED}✗ Authentication failed: {e}{Style.RESET_ALL}")
                
        # New authentication setup
        print(f"{Fore.YELLOW}Authentication Setup Required{Style.RESET_ALL}")
        print("1. Run: ytmusicapi auth")
        print("2. Follow the browser instructions")
        print("3. This will create the auth file automatically")
        
        choice = input(f"{Fore.CYAN}Continue with basic access? (y/n): {Style.RESET_ALL}").lower()
        if choice == 'y':
            try:
                self.ytmusic = YTMusic()
                print(f"{Fore.GREEN}✓ Basic access enabled{Style.RESET_ALL}")
                return True
            except Exception as e:
                print(f"{Fore.RED}✗ Setup failed: {e}{Style.RESET_ALL}")
                return False
        return False
    
    def search_music(self, query: str, limit: int = 10) -> List[Track]:
        """Search for music tracks"""
        if not self.ytmusic:
            return []
            
        try:
            loader = AnimatedLoader(f"Searching for '{query}'")
            loader.start()
            
            results = self.ytmusic.search(query, filter="songs", limit=limit)
            tracks = []
            
            for result in results:
                track = Track(
                    title=result.get('title', 'Unknown'),
                    artist=", ".join([artist['name'] for artist in result.get('artists', [])]) if result.get('artists') else 'Unknown Artist',
                    duration=result.get('duration', 'Unknown'),
                    video_id=result.get('videoId', ''),
                    thumbnail=result.get('thumbnails', [{}])[0].get('url', '') if result.get('thumbnails') else ''
                )
                tracks.append(track)
            
            loader.stop()
            return tracks
            
        except Exception as e:
            loader.stop()
            print(f"{Fore.RED}Search error: {e}{Style.RESET_ALL}")
            return []
    
    def display_search_results(self, tracks: List[Track]):
        """Display search results with formatting"""
        if not tracks:
            print(f"{Fore.RED}No results found{Style.RESET_ALL}")
            return
            
        print(f"\n{Fore.CYAN}🎵 Search Results:{Style.RESET_ALL}")
        print(f"{Fore.BLUE}{'='*80}{Style.RESET_ALL}")
        
        for i, track in enumerate(tracks, 1):
            print(f"{Fore.GREEN}{i:2d}.{Style.RESET_ALL} {Fore.WHITE}{track.title}{Style.RESET_ALL}")
            print(f"     {Fore.YELLOW}Artist:{Style.RESET_ALL} {track.artist}")
            print(f"     {Fore.MAGENTA}Duration:{Style.RESET_ALL} {track.duration}")
            if i < len(tracks):
                print()
    
    def play_track(self, track: Track):
        """Simulate playing a track with animation"""
        print(f"\n{Fore.GREEN}🎵 Now Playing:{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}♪ {track.title}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}♫ by {track.artist}{Style.RESET_ALL}")
        print(f"{Fore.MAGENTA}⏱ Duration: {track.duration}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'-'*60}{Style.RESET_ALL}")
        
        self.current_track = track
        self.is_playing = True
        self._show_playing_animation()
    
    def _show_playing_animation(self):
        """Show animated playing indicator"""
        notes = ["♪", "♫", "♪", "♬", "♩", "♪"]
        bars = ["▁", "▂", "▃", "▄", "▅", "▆", "▇", "█", "▇", "▆", "▅", "▄", "▃", "▂"]
        
        print(f"\n{Fore.GREEN}Press Ctrl+C to stop playback{Style.RESET_ALL}")
        
        try:
            for cycle in range(30):  # About 30 seconds of animation
                if not self.is_playing:
                    break
                    
                for i in range(len(bars)):
                    if not self.is_playing:
                        break
                        
                    note = notes[i % len(notes)]
                    bar_pattern = "".join([bars[(i + j) % len(bars)] for j in range(12)])
                    
                    print(f"\r{Fore.GREEN}{note} {Fore.CYAN}{bar_pattern}{Fore.GREEN} {note} {Fore.YELLOW}Playing...{Style.RESET_ALL}", 
                          end="", flush=True)
                    time.sleep(0.15)
                    
        except KeyboardInterrupt:
            self.is_playing = False
        
        print(f"\n{Fore.YELLOW}♪ Playback stopped{Style.RESET_ALL}")
    
    def show_menu(self):
        """Display the main menu"""
        print(f"\n{Fore.CYAN}🎵 YouTube Music Terminal{Style.RESET_ALL}")
        print(f"{Fore.BLUE}{'='*35}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1.{Style.RESET_ALL} 🔍 Search music")
        print(f"{Fore.GREEN}2.{Style.RESET_ALL} 📋 My playlists")
        print(f"{Fore.GREEN}3.{Style.RESET_ALL} 📈 Trending")
        print(f"{Fore.GREEN}4.{Style.RESET_ALL} ⚙️  Settings")
        print(f"{Fore.RED}q.{Style.RESET_ALL} 🚪 Quit")
        print(f"{Fore.BLUE}{'-'*35}{Style.RESET_ALL}")
    
    def run(self):
        """Main application loop"""
        if not self.authenticate():
            print(f"{Fore.RED}Authentication failed. Exiting...{Style.RESET_ALL}")
            return
            
        try:
            while True:
                self.show_menu()
                choice = input(f"{Fore.CYAN}Select option: {Style.RESET_ALL}").strip().lower()
                
                if choice == 'q':
                    print(f"{Fore.YELLOW}Thanks for using YouTube Music Terminal! 🎵{Style.RESET_ALL}")
                    break
                elif choice == '1':
                    self._handle_search()
                elif choice == '2':
                    self._handle_playlists()
                elif choice == '3':
                    self._handle_trending()
                elif choice == '4':
                    self._handle_settings()
                else:
                    print(f"{Fore.RED}Invalid option. Please try again.{Style.RESET_ALL}")
                    input("Press Enter to continue...")
                    
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Goodbye! 👋{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}An error occurred: {e}{Style.RESET_ALL}")
    
    def _handle_search(self):
        """Handle music search functionality"""
        query = input(f"{Fore.CYAN}🔍 Enter search query: {Style.RESET_ALL}").strip()
        if not query:
            return
            
        tracks = self.search_music(query)
        if tracks:
            self.display_search_results(tracks)
            
            try:
                choice = input(f"\n{Fore.CYAN}Select track number (or Enter to go back): {Style.RESET_ALL}")
                if choice.strip():
                    index = int(choice) - 1
                    if 0 <= index < len(tracks):
                        self.play_track(tracks[index])
                    else:
                        print(f"{Fore.RED}Invalid selection{Style.RESET_ALL}")
                        input("Press Enter to continue...")
            except ValueError:
                print(f"{Fore.RED}Please enter a valid number{Style.RESET_ALL}")
                input("Press Enter to continue...")
    
    def _handle_playlists(self):
        """Handle playlist viewing (placeholder)"""
        print(f"{Fore.YELLOW}📋 Playlists feature coming soon!{Style.RESET_ALL}")
        input("Press Enter to continue...")
    
    def _handle_trending(self):
        """Handle trending music (placeholder)"""
        print(f"{Fore.YELLOW}📈 Trending feature coming soon!{Style.RESET_ALL}")
        input("Press Enter to continue...")
    
    def _handle_settings(self):
        """Handle settings (placeholder)"""
        print(f"{Fore.YELLOW}⚙️  Settings feature coming soon!{Style.RESET_ALL}")
        input("Press Enter to continue...")

def main():
    """Entry point of the application"""
    try:
        client = YouTubeMusicClient()
        client.run()
    except Exception as e:
        print(f"{Fore.RED}Fatal error: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()

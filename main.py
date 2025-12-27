import os 
import pygame

def play(folder , song_name) -> any:
    
    file_path = os.path.join(folder, song_name)
    
    if not os.path.exists(file_path):
        print("File not Found")
        return
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    print("="*35)
    print(f"\n Now playing: {song_name}")
    print("="*35)
    print("Commands: [P]ause, [U]npause, [S]top, [R]ewind, [V]olumn, [G]o back")
    print("="*35)
    while True:
        
        command = input('----> ').upper()
        
        if command == 'P':
            pygame.mixer.music.pause()
            print('Song Paused')
        elif command == 'U':
            pygame.mixer.music.unpause()
            print(f'Continuing {song_name}')
        elif command == "S":
            pygame.mixer.music.stop()
            return
        elif command == "R":
            pygame.mixer.music.rewind()
        elif command == "G" or command == "Q":
            break
        elif command == "V":
            print(pygame.mixer.music.get_volume()*100)
            try:
                Volumn: float = int(input("Enter the Volumn --> "))
                pygame.mixer.music.set_volume(Volumn/100)
            except ValueError:
                print("Enter a valid Value")    
            
        else:
            print('Invalid command')
            



def main() -> any:
    
    try:
        pygame.mixer.init()
        
    except pygame.error as e:
        print("Init error", e)
        return
    
    
    folder = 'music'
    
    if not os.path.isdir(folder):
        print(f"Folder not found -- {folder}") 
        
    mp3_files = [file for file in os.listdir(folder) if file.endswith("mp3")] 
    
    if not mp3_files:
        print("No music file found")
        
    while True:
        print("---- MP3 Player ----")
        print("song list")
        
        for index, song in enumerate(mp3_files, start=1):
            print(f"{index} -- {song}") 
        
        print("="*35)    
        choice_input: int = input("\n Enter the Song Number to play (Q -> Quit) --> ")
        
        if choice_input.upper() == 'Q':
            print("Closed! --")
            break       
    
        if not choice_input.isdigit():
            print("Enter a Valid Number")
            continue
        
        choice = int(choice_input) - 1 
        
        if 0 <= choice < len(mp3_files):
            play(folder, mp3_files[choice])
        else:
            print('Invalid choice')
    
if __name__ == "__main__":
    main()
import yt_dlp
import vlc
import time

def play_ytMusic(url):
    
    ydl_opts = {
        'format' : 'bestaudio/best',
        'quiet' : True,
        'noplaylist': True,
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        audioUrl = info['url']
        title = info.get('title', 'Unknown Title')
        
    instance = vlc.Instance()
    player = instance.media_player_new()
    media = instance.media_new(audioUrl)
    player.set_media(media)
    
    print("="*30)
    print(f"Now Streaming: {title}")
    player.play()
    
    while True:
        print("="*30)
        print('[P]ause, [R]esume  , [V]olumn , [S]top , [F]orward + 10 , [B]ackward - 10')
        choice = input("--> ").upper()
        
        if choice == "P":
            player.pause()
        
        elif choice == "R":
            player.play()
        
        elif choice == "V":
            print(f"Current Value -> {player.audio_get_volume()}")
            volume = int(input("Enter the volume (0-100): "))
            safe_vol = max(0, min(100, volume))
            player.audio_set_volume(safe_vol)
        
        elif choice == "F":
            player.set_time(player.get_time() + 10000)
        
        elif choice == "B":
            player.set_time(player.get_time() - 10000)
        
        elif choice == "S":
            player.stop()
            break
        
        else:
            print("Enter a valid value")
            
        
while True:
    url = input("Enter the YT URL: ")
    play_ytMusic(url)
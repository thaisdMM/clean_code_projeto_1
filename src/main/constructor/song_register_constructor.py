from src.view.song_register_view import SongRegisterView

def song_register_process():
    # criou um objeto da classe SongRegisterView
    song_register_view = SongRegisterView()
    # instancia do controller

    # mantem o mesmo nome para ficar mais facil de buscar
    new_song_informations = song_register_view.registry_song_initial()
    # enviar new_song_informations para controller
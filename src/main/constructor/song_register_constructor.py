from src.view.song_register_view import SongRegisterView
from src.controllers.song_register_controller import SongRegisterController


def song_register_process():
    # criou um objeto da classe SongRegisterView
    song_register_view = SongRegisterView()
    # instancia do controller
    song_register_controller = SongRegisterController()

    # mantem o mesmo nome para ficar mais facil de buscar
    new_song_informations = song_register_view.registry_song_initial()

    # enviar new_song_informations para controller
    # view pega as informações(new_song_information) e passa para o controler que retorna um resposta
    response = song_register_controller.insert(new_song_informations)
    if response["success"]:
        song_register_view.register_song_success(response)
    else:
        song_register_view.register_song_fail(response)

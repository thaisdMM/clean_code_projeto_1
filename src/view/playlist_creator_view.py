import os
import platform


class PlaylistCreatorView:
    def playlist_creator_success(self, controller_response: dict) -> None:
        self.__clear()
        print("Playlist criada com sucesso! \n\n")

        for music in controller_response["playlist"]:
            message = """
                Titulo da musica: {}
                Artista: {}
                Ano de publicacao: {}
""".format(
                music.title, music.artist, music.year
            )
            print(message)

    def playlist_creator_fail(self, controller_response: dict) -> None:
        self.__clear()
        message = """
            Erro na criacao da playlist:
            
            *Erro: {}
            """.format(
            controller_response["error"]
        )
        print(message)

    def __clear(self):
        if platform.system() == "Windows":
            os.system("cls")
        else:
            # Assume que outros sistemas são baseados em Unix
            os.system("clear")

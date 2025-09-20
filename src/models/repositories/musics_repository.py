from src.models.entities.music import Music


class __MusicsRepository:
    def __init__(self):
        self.__music_list = []

    # está representando o banco de dados, pode trocar depois por banco de dados
    def insert_music(self, music: Music) -> None:
        self.__music_list.append(music)

    def find_music(self, music_title: str) -> Music:
        for music in self.__music_list:
            if music.title == music_title:
                return music
        return None

    def get_all_songs(self) -> list:
        return self.__music_list


# para usar a mesma lista e nao istanciar varias listas __
# Singleton = Disign Pattern
musics_repository = __MusicsRepository()

# Clean Code Music Manager

A Python application for managing music collections, demonstrating clean code principles and architectural patterns.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Design Patterns](#design-patterns)
- [Clean Code Principles](#clean-code-principles)

## Overview

This project is a music management system built with clean code principles in mind. It allows users to register songs and create randomized playlists from their collection. The application demonstrates proper separation of concerns through a well-structured architecture.

## Features

- **Song Registration**: Add new songs to your music collection with title, artist, and year
- **Playlist Creation**: Generate randomized playlists from registered songs
- **Data Validation**: Input validation for song information
- **Duplicate Prevention**: Prevents registering the same song multiple times
- **Error Handling**: Comprehensive error handling and user feedback

## Architecture

The application follows a clean architecture pattern with clear separation of concerns:

```
View Layer → Controller Layer → Model/Repository Layer
```

### Components

1. **View Layer**: Handles user interface and input/output operations
2. **Controller Layer**: Contains business logic and coordinates between views and models
3. **Model Layer**: Represents data entities and storage mechanisms
4. **Main Layer**: Entry point and process constructors that orchestrate the application flow

## Project Structure

```
src/
├── controllers/
│   ├── playlist_creator_controller.py
│   └── song_register_controller.py
├── main/
│   ├── constructor/
│   │   ├── playlist_creator_constuctor.py
│   │   └── song_register_constructor.py
│   └── process_handler.py
├── models/
│   ├── entities/
│   │   └── music.py
│   └── repositories/
│       └── musics_repository.py
└── view/
    ├── first_view.py
    ├── playlist_creator_view.py
    └── song_register_view.py
```

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd clean_code_projeto_1
   ```

2. Ensure you have Python 3.x installed

3. No external dependencies are required - the application uses only Python standard library

## Usage

Run the application with:

```bash
python run.py
```

### Menu Options

1. **Register Song**: Add a new song to your collection

   - Enter song title, artist, and year of publication
   - The system validates input and prevents duplicates

2. **Create Playlist**: Generate a randomized playlist

   - Creates a shuffled playlist from all registered songs
   - Displays all songs in the playlist with their details

3. **Exit**: Close the application

## Design Patterns

### Singleton Pattern

The `musics_repository` in [musics_repository.py](src/models/repositories/musics_repository.py) implements the Singleton pattern to ensure only one instance of the music list exists throughout the application:

```python
musics_repository = __MusicsRepository()
```

This approach:

- Prevents multiple instances of the music collection
- Ensures data consistency across the application
- Provides a global access point to the repository

## Clean Code Principles

This project demonstrates several clean code principles:

1. **Single Responsibility Principle**: Each class and method has one clear purpose
2. **Separation of Concerns**: Different layers handle different responsibilities
3. **Meaningful Naming**: Clear, descriptive names for classes, methods, and variables
4. **Error Handling**: Proper exception handling with meaningful error messages
5. **Code Comments**: Explanatory comments in Portuguese describing functionality
6. **Consistent Structure**: Uniform organization across modules

### Example - Song Registration Controller

The [SongRegisterController](src/controllers/song_register_controller.py) demonstrates clean code by:

- Breaking down complex operations into private methods
- Having each method perform a single responsibility
- Using descriptive method names
- Implementing proper error handling
- Returning consistent response formats

## Contributing

This project is designed as an educational example of clean code principles. Feel free to fork and experiment with improvements while maintaining the clean architecture principles.

## License

This project is available for educational purposes and demonstrates clean code concepts in Python.

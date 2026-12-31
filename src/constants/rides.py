from src.constants.area import Area


# Nexos entre áreas del parque
NEXUS_CARTOON_OLDWEST = {
    "location": (22, 10), # (x: horizontal, y: vertical)
    "areas": {Area.CARTOON, Area.OLD_WEST}
}
NEXUS_OLDWEST_SUPERHEROES = {
    "location": (17, 13),
    "areas": {Area.OLD_WEST, Area.SUPER_HEROES}
}
NEXUS_SUPERHEROES_MOVIEWORLD = {
    "location": (4, 9),
    "areas": {Area.SUPER_HEROES, Area.MOVIE_WORLD}
}
NEXUS_MOVIEWORLD_CARTOON = {
    "location": (14, 6),
    "areas": {Area.MOVIE_WORLD, Area.CARTOON}
}
NEXUS_SHORTCUT_SUPERHEROES_MOVIEWORLD = {
    "location": (14, 9),
    "areas": {Area.SUPER_HEROES, Area.MOVIE_WORLD}
}


# Atracciones del área Cartoon
AVENTURA_SCOOBY = {
    "name": "La Aventura de Scooby-Doo",
    "location": (17, 8), # (x: horizontal, y: vertical)
    "area": Area.CARTOON
}
LOONEYS_CORREO_AEREO = {
    "name": "Looney Tunes Correo Aéreo",
    "location": (23, 7),
    "area": Area.CARTOON
}
PATO_LUCAS_COCHES = {
    "name": "Pato Lucas Coches Locos",
    "location": (21, 6),
    "area": Area.CARTOON
}
COYOTE = {
    "name": "Wile E. Coyote Zona de Explosión",
    "location": (22, 4),
    "area": Area.CARTOON
}
GOSSAMER = {
    "name": "La Captura de Gossamer",
    "location": (23, 4),
    "area": Area.CARTOON
}
PIOLIN_SILVESTRE = {
    "name": "Piolin y Silvestre Paseo en Autobús",
    "location": (25, 5),
    "area": Area.CARTOON
}
CORRECAMINOS = {
    "name": "Correcaminos Bip Bip",
    "location": (25, 6),
    "area": Area.CARTOON
}
CARTOON_CAROUSEL = {
    "name": "Cartoon Carousel",
    "location": (28, 4),
    "area": Area.CARTOON
}
EMERGENCIAS_PATO_LUCAS = {
    "name": "Emergencias Pato Lucas",
    "location": (28, 3),
    "area": Area.CARTOON
}
LINDO_GATITO = {
    "name": "He visto un Lindo Gatito",
    "location": (27, 3),
    "area": Area.CARTOON
}
A_TODA_MAQUINA = {
    "name": "¡A Toda Máquina!",
    "location": (30, 2),
    "area": Area.CARTOON
}
ACADEMIA_PILOTOS_BABY_LOONEYS = {
    "name": "Academia de Pilotos Baby Looney Tunes",
    "location": (24, 1),
    "area": Area.CARTOON
}
ESCUELA_CONDUCCION_YABBA = {
    "name": "Escuela de Conducción Yabba-Dabba Doo",
    "location": (29, 1),
    "area": Area.CARTOON
}
ACME_JUEGOS_AGUA = {
    "name": "ACME Juegos de Agua",
    "location": (28, 5),
    "area": Area.CARTOON
}
RAPIDOS_ACME = {
    "name": "Rápidos ACME",
    "location": (27, 6),
    "area": Area.CARTOON
}
CONVOY_CAMIONES = {
    "name": "Convoy de Camiones",
    "location": (27, 8),
    "area": Area.CARTOON
}
SCOOBY_TEA_PARTY = {
    "name": "Scooby Doo Tea Party",
    "location": (24, 8),
    "area": Area.CARTOON
}
TOM_JERRY_PICNIC = {
    "name": "Tom & Jerry Picnic en el Parque",
    "location": (24, 10),
    "area": Area.CARTOON
}


# Atracciones del área Old West Territory
RIO_BRAVO = {
    "name": "Rio Bravo",
    "location": (22, 13),
    "area": Area.OLD_WEST
}
CARROS_MINA = {
    "name": "Los Carros de la Mina",
    "location": (26, 15),
    "area": Area.OLD_WEST
}
COASTER_EXPRESS = {
    "name": "Coaster Express",
    "location": (24, 15),
    "area": Area.OLD_WEST
}
CATARATAS_SALVAJES = {
    "name": "Cataratas Salvajes",
    "location": (17, 15),
    "area": Area.OLD_WEST
}


# Atracciones del área DC Super Heroes World
BATMAN = {
    "name": "Batman Gotham City Escape",
    "location": (16, 13),
    "area": Area.SUPER_HEROES
}
JOKER_COCHES = {
    "name": "The Joker Coches de Choque",
    "location": (10, 12),
    "area": Area.SUPER_HEROES
}
ENIGMA = {
    "name": "La Venganza del Enigma",
    "location": (10, 11),
    "area": Area.SUPER_HEROES
}
MR_FREEZE = {
    "name": "Mr. Freeze Fábrica de Hielo",
    "location": (7, 10),
    "area": Area.SUPER_HEROES
}
SHADOWS_ARKHAM = {
    "name": "Shadows of Arkham",
    "location": (9, 14),
    "area": Area.SUPER_HEROES
}
LUTHOR_INVERTATRON = {
    "name": "Lex Luthor Invertatron",
    "location": (5, 12),
    "area": Area.SUPER_HEROES
}
SUPERMAN = {
    "name": "Superman Atracción de Acero",
    "location": (3, 13),
    "area": Area.SUPER_HEROES
}


# Atracciones del área Movie World Studios
HOTEL_EMBRUJADO = {
    "name": "Hotel Embrujado",
    "location": (7, 7),
    "area": Area.MOVIE_WORLD
}
STUNT_FALL = {
    "name": "Stunt Fall",
    "location": (4, 4),
    "area": Area.MOVIE_WORLD
}
OSO_YOGUI = {
    "name": "Oso Yogui",
    "location": (5, 3),
    "area": Area.MOVIE_WORLD
}
CINE_TOUR = {
    "name": "Cine Tour",
    "location": (10, 3),
    "area": Area.MOVIE_WORLD
}

RIDES = [
    AVENTURA_SCOOBY,
    LOONEYS_CORREO_AEREO,
    PATO_LUCAS_COCHES,
    COYOTE,
    GOSSAMER,
    PIOLIN_SILVESTRE,
    CORRECAMINOS,
    CARTOON_CAROUSEL,
    EMERGENCIAS_PATO_LUCAS,
    LINDO_GATITO,
    A_TODA_MAQUINA,
    ACADEMIA_PILOTOS_BABY_LOONEYS,
    ESCUELA_CONDUCCION_YABBA,
    ACME_JUEGOS_AGUA,
    RAPIDOS_ACME,
    CONVOY_CAMIONES,
    SCOOBY_TEA_PARTY,
    TOM_JERRY_PICNIC,
    RIO_BRAVO,
    CARROS_MINA,
    COASTER_EXPRESS,
    CATARATAS_SALVAJES,
    BATMAN,
    JOKER_COCHES,
    ENIGMA,
    MR_FREEZE,
    SHADOWS_ARKHAM,
    LUTHOR_INVERTATRON,
    SUPERMAN,
    HOTEL_EMBRUJADO,
    STUNT_FALL,
    OSO_YOGUI,
    CINE_TOUR
]
import math

def uebertragungsdauer_s(groesse, bandbreite, overhead):
    if groesse < 0 or bandbreite < 1 or overhead < 0 or overhead >= 100:
        return -1
    else:
        uebertragungsdauer_s = math.ceil(groesse * 8 * 100 / (bandbreite * (100 - overhead)))
        return uebertragungsdauer_s
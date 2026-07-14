import sqlite3

conn = sqlite3.connect('chinook.db')

cursor = conn.cursor()

result= cursor.execute("""
    SELECT a.Name, al.Title, t.Name, t.Composer, t.Milliseconds, t.UnitPrice
               FROM artists AS a
               JOIN albums AS al
               USING(ArtistId)
               JOIN tracks AS t
               USING(AlbumId);
""").fetchmany(10)

print(result)

conn.close()
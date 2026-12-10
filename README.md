# Meme Generator
Meme Generator je spletna aplikacija, ki omogoča nalaganje slike,
vnos zgornjega in spodnjega besedila ter generiranje mema.

## Uporabljene tehnologije
- Python
- Flask
- Pillow
- HTML
- Docker

## Zagon aplikacije z Dockerjem
Gradnja Docker slike:
```bash
docker build -t meme-generator .
```

Zagon kontejnerja:
```bash
docker run -p 5000:5000 meme-generator
```
Aplikacija je dostopna na http://localhost:5000.

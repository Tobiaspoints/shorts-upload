"""Runs on GitHub: pull well-tested mate-in-1 puzzles with exactly one mating move from Lichess's CC0 set."""
import duckdb, chess, json, random
from huggingface_hub import snapshot_download
d = snapshot_download("Lichess/chess-puzzles", repo_type="dataset", allow_patterns=["*.parquet"])
rows = duckdb.sql(f"""select PuzzleId, FEN, Moves, Rating, NbPlays, Popularity from '{d}/**/*.parquet'
 where list_contains(Themes,'mateIn1') and NbPlays>=500 and Popularity>=85 and RatingDeviation<=90""").fetchall()
bands = [(400,650),(700,850),(950,1150),(1300,1500),(1600,1800),(1850,2100),(2101,3200)]; random.seed(29); random.shuffle(rows); out = {f"{a}-{b}": [] for a, b in bands}
for i, f, m, r, n, p in rows:
    for a, b in bands:
        L = out[f"{a}-{b}"]
        if a <= r <= b and len(L) < 40:
            x = chess.Board(f); o, s = m.split(); x.push_uci(o); mates = []
            for y in list(x.legal_moves):
                x.push(y); mates += [y.uci()] if x.is_checkmate() else []; x.pop()
            if mates == [s]: L.append(dict(id=i, fen=f, moves=m, rating=r, plays=n, white=x.turn, pieces=len(x.piece_map()), promo=len(s) > 4, piece=x.piece_at(chess.parse_square(s[:2])).symbol().upper()))
json.dump(out, open("chess/puzzles.json", "w"), indent=0); print({k: len(v) for k, v in out.items()}, len(rows))

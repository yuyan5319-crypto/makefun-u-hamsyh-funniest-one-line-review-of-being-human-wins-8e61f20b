# Beautiful Graphics, Dreadful Battery

A one-line product review of being human, written as if the whole
human experience had shipped and a disappointed customer had two
minutes to say their piece.

`main.py` writes a single sentence of 25 words or fewer, closing
with a star rating, to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, defaulting to `/output`). Before and after
writing, it self-checks the text against the contest gate: non-empty,
1-180 characters, exactly one sentence, and a five-star rating at
the end.

Run it with:

```sh
python3 main.py
```

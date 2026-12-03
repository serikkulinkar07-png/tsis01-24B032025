# Low-fidelity wireframe — mobile (375 px)

```
+-----------------------------+
| IS Inkar    [KK][RU][EN] [≡]|   ← sticky header; [≡] = data-testid="menu"
+-----------------------------+
| (menu open: full-width list)|
|  Intro                      |
|  Education                  |
|  Subjects                   |
|  ...                        |
|  Privacy                    |
+-----------------------------+
|        +---------+          |
|        |  photo  |          |
|        +---------+          |
|  Technology meets Business  |
|  INKAR SERIKKUL             |
|  Short introduction         |
|  [ View education ]         |
+-----------------------------+
| Education                   |
| [ KBTU card        ]        |
| [ РФМШ card        ]        |
+-----------------------------+
| Subjects (1 column)         |
| [card] [card] ...           |
+-----------------------------+
| Activities / Achievements / |
| Interests (stacked cards)   |
+-----------------------------+
| Projects                    |
| Plans                       |
| Contact (full-width buttons)|
| Privacy                     |
| footer                      |
+-----------------------------+
```

Language buttons stay in the header (outside the menu) so they are visible without opening it; the menu button only reveals section links. All blocks are single-column with `max-width: 100%` to avoid horizontal scrolling (NFR-01, AC-06).

# anime-filler-db

Open dataset of filler episode information for anime, indexed by Kitsu ID
(plus MAL, AniDB, and AniList IDs).

## What is this?

Each anime has its filler episodes classified using the same taxonomy as
[animefillerlist.com](https://www.animefillerlist.com/) (`manga_canon`,
`mixed_canon_filler`, `anime_canon`, `filler`). The data is published as
static JSON files served via GitHub Pages, ready to be consumed by addons,
scripts, or apps.

## Endpoints

Base URL: `https://enrico9034.github.io/anime-filler-db/`

| Path | Description |
|------|-------------|
| `data/{kitsu_id}.json` | Single anime entry |
| `all.json` | Bundle with every anime |
| `index-by-kitsu.json` | `{kitsu_id: entry}` lookup map |
| `index-by-mal.json` | `{mal_id: entry}` lookup map |
| `index-by-anidb.json` | `{anidb_id: entry}` lookup map |
| `index-by-anilist.json` | `{anilist_id: entry}` lookup map |
| `unmatched.json` | Anime the bot could not auto-map |

## Schema

See [SCHEMA.md](SCHEMA.md) for the full data shape.

## Contributing

Pull requests welcome. The most useful contribution is resolving entries in
`unmatched.json` by adding mappings to `overrides/slug-to-kitsu.json`.

## Data source

Filler classifications come from animefillerlist.com. ID mappings come from
[manami-project/anime-offline-database](https://github.com/manami-project/anime-offline-database)
and the Kitsu API. The dataset is updated weekly by a private bot.

## License

[MIT](LICENSE).

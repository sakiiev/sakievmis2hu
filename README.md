# sakievmis2hu bot

A Telegram bot that posts images from booru sites.

> [!WARNING]
> This bot was created for personal use only. I won't accept any pull requests, but feel free to fork this project if you find it useful.

## Installation

Requires [uv](https://docs.astral.sh/uv/).

1. `git clone https://github.com/sakiiev/sakievmis2hu.git`
2. `uv sync`
3. Create `.env` by copying `.env_example` and changing variables
4. `uv run sakievmis2hu`

## Usage

Send to your bot `/post <link-to-a-booru-post>` and it will automatically download and post an image with a caption.

## Roadmap

- [ ] Support for more boorus (Danbooru, Safebooru)
- [ ] Submissions support
- [ ] Localization (`ru`, `uk`)

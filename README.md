# Spotify Listening History Explorer

Explore your Spotify listening history with interactive statistics, charts, artist rankings, track details, and genre breakdowns.

## Open the website

**[Launch Spotify Listening History Explorer](https://jaydenlai7-a11y.github.io/Spotify-listening-history/)**

The website runs in your browser. You do not need to install an app or create an account for this tool.

## Getting your listening history from Spotify

For your complete listening history, request Spotify's **Extended streaming history** export.

1. Open Spotify's [Account Privacy page](https://www.spotify.com/account/privacy/) and sign in to the Spotify account whose history you want.
2. Find **Download your data**.
3. Select **Extended streaming history**. This is the important option for an account-lifetime history. The standard Account data package contains only a limited recent period of streaming history.
4. Submit the request.
5. Check the email address associated with your Spotify account and follow Spotify's confirmation link if one is sent.
6. Wait for Spotify's email saying your data is ready, then download the ZIP archive.
7. Keep the ZIP file somewhere easy to find. You do not need to unzip it before using this website.

Spotify explains the contents of its data export in its official [Understanding your data guide](https://support.spotify.com/article/understanding-your-data/). The export is provided as JSON files inside a ZIP archive.

## How to use the website

1. Open the [Listening History Explorer](https://jaydenlai7-a11y.github.io/Spotify-listening-history/).
2. Select **Choose your zip or JSON files**.
3. Choose the ZIP archive you downloaded from Spotify. You can also select individual Spotify `Streaming_History_Audio` or `Streaming_History_Video` JSON files.
4. Wait for the website to finish reading the files. A status message will show how many plays and files were loaded.
5. Explore your listening statistics. You can add more history files later; duplicate plays are filtered when files are loaded together.

**Tip:** For the most complete results, use the Extended streaming history ZIP rather than only the standard Account data export.

## Features

### Listening overview

- **Total time listened** — see your listening time in hours and minutes (and days for large totals).
- **Estimated play count** — an estimate based on each track's longest recorded play.
- **Unique tracks and artists/shows** — see how many distinct items appear in the selected data.
- **Top song, album, and artist/show** — highlight the leading items for your current filters.

### Filters and rankings

- Filter by one or more **years** and **months**. Leave them unselected to include all years or months.
- Choose **Music**, **Podcasts & video**, or **Everything**.
- Rank lists by **Time listened** or **Play count**.
- Show the top **5**, **10**, or **25** results.
- Enable **Ignore plays under 30 s** to exclude very short plays from the overview, rankings, and chart.

### Listening activity chart

- View listening time by **year**, **month**, or **day**, depending on the selected date filters.
- Select a year or month bar to filter the data to that period.

### Track, album, and artist details

Select an item in a top card or ranking to open its detail view. Depending on the item, details include:

- First and last recorded listening dates.
- Total listening time and estimated plays.
- Peak months and peak days.
- Top tracks for an album or artist/show.

### Genre breakdown

The **Genres** section estimates your listening by genre using artist tags from [MusicBrainz](https://musicbrainz.org/).

- **Look up genres** checks artists in your loaded music history, prioritizing the artists that account for the largest share of your listening time.
- The lookup targets artists covering approximately **90% of your music listening time**.
- Up to three available MusicBrainz tags are used for each artist. An artist's listening time is split evenly across those tags so the same listening time is not counted multiple times.
- See your leading genres and the leading genre by year or month.
- **Download genres.json** saves the genre lookup data.
- **Download artists.json** creates a ranked artist list for updating the repository's shared genre database.

Genre results depend on MusicBrainz artist matches and available tags. Some artists may have no matching tags, and genre labels are community tags rather than Spotify's official genre classifications.

#### Keeping the shared genre database updated

The repository includes a GitHub Actions workflow that updates `genres.json` when `artists.json` is pushed.

1. In the website, load your listening history.
2. In the Genres section, select **Download artists.json**.
3. In this GitHub repository, replace the existing `artists.json` with the downloaded file and commit the change to `main`.
4. Open the repository's **Actions** tab and select **Update genres** to follow the workflow. A push to `artists.json` also starts it automatically.
5. When the workflow finishes successfully, it commits new genre matches to `genres.json`. The website loads that shared genre data the next time it is opened or refreshed.

The workflow adds missing artists to the existing genre database; it does not require you to replace `genres.json` manually.

## Privacy and data handling

- Your Spotify listening-history files are read and analyzed in your browser; the listening records are not uploaded to this GitHub Pages website.
- The website may request the public `genres.json` file from this repository.
- If you use **Look up genres**, artist names are sent to the MusicBrainz public API to find artist tags. Your listening-history JSON files are not sent to MusicBrainz.
- Genre lookups may be saved in your browser's local storage. Downloaded `artists.json` and `genres.json` files are created on your device.

## Notes on interpreting the statistics

- Spotify records the time played for each stream in milliseconds. The website adds those durations to calculate total listening time.
- Spotify's export does not provide the actual full track length in the fields used by this tool. The displayed play count is therefore an **estimate**: each play's duration is divided by the longest single play recorded for that track.
- The 30-second filter is optional and only changes the current analysis; it does not edit your Spotify export.
- Results reflect the files you load. If you only load part of your export, the statistics will only represent that portion.

## Links

- **Website:** https://jaydenlai7-a11y.github.io/Spotify-listening-history/
- **GitHub repository:** https://github.com/jaydenlai7-a11y/Spotify-listening-history
- **Spotify Account Privacy:** https://www.spotify.com/account/privacy/
- **Spotify — Understanding your data:** https://support.spotify.com/article/understanding-your-data/
- **MusicBrainz:** https://musicbrainz.org/

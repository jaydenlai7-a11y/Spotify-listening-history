# Spotify Listening History Explorer

Explore your Spotify listening history with interactive statistics, charts, artist rankings, track details, genre breakdowns, and discovery tools for finding patterns in your listening habits.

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
5. Explore the **Overview** and **Discover** tabs. You can add more history files later; duplicate plays are filtered when files are loaded together.

**Tip:** For the most complete results, use the Extended streaming history ZIP rather than only the standard Account data export.

## Features

### Overview

The Overview tab summarizes your listening and lets you explore your most-played music.

- **Listening summary** — total time listened, estimated play count, and counts of different songs and artists/shows.
- **Top items** — your leading song, album, and artist/show for the current selection.
- **Rankings** — browse songs, albums, and artists/shows, ranked by time listened or estimated play count.
- **Activity chart** — view listening time by year, month, or day, depending on your date filters. Select a year or month bar to filter the view.
- **Item details** — select a song, album, or artist to see first and last listened dates, total listening time, estimated plays, peak months and days, and top tracks for albums and artists/shows.

### Filters and rankings

- Filter by one or more **years** and **months**. Leave them unselected to include all years or months.
- Choose **Music**, **Podcasts & video**, or **Everything**.
- Rank lists by **Time listened** or **Play count**.
- Show the top **5**, **10**, or **25** results.
- Enable **Ignore plays under 30 s** to exclude very short plays from the Overview summary, rankings, chart, and genre analysis.

### Discover

The Discover tab looks for patterns that are easy to miss in a normal top-listening chart. Its sections use the selected year and month filters.

#### Obsessions

Find songs you replayed most intensely in a short period.

- Ranks songs by their highest number of plays inside a rolling **24-hour**, **7-day**, or **30-day** window.
- Shows when the most intense replay window began.
- Requires at least three qualifying plays of a song.
- Only plays lasting **30 seconds or more** count.

#### Forgotten

Find music and artists that have faded from your listening history, as well as artists you eventually returned to.

- **Fallen favorites** — artists that once accounted for a large share of your listening but have since faded. An artist needs at least two hours of listening in their peak year to qualify.
- **Forgotten songs** — songs with at least 10 recorded plays that have not been played in over a year.
- **Comeback artists** — artists you returned to after a gap of at least a year. The return is shown when it falls within the selected date range.
- The one-year comparisons are measured relative to the end of the loaded listening-history data, not necessarily today's date.

#### Streaks

Explore consistency and recurring patterns in your listening.

- **Daily listening streaks** — longest and latest consecutive-day streaks, average streak length, and longest break between listening days.
- **Listening habits** — number of days with more than one hour of listening, most active weekday, and most active month.
- **Calendar heatmap** — browse listening activity by day and select a date to see its top songs and artists.
- **Song, artist, album, and genre streaks** — find items or genres that appear on consecutive listening days.
- **Discovery streak** — the longest run of consecutive days on which you first listened to a new artist.
- Active listening days and Discover streak calculations use plays of at least 30 seconds. Genre streaks require genre data.

#### Suggestions

Get ideas based on artists already present in your listening history. Suggestions require genre data to be available.

- **Hidden gems** — less-played artists (2–15 plays) that share genre tags with your most-listened music.
- **Expand your taste** — less-played artists that combine familiar genre tags with less-common tags in your history.
- **Revisit these** — artists whose listening has faded from a previous peak.
- These are recommendations from your existing history, not brand-new artists from an external catalog. The app does not currently generate new-to-you artist recommendations.

### Genre breakdown

The **Genres** section estimates your listening by genre using artist tags from [MusicBrainz](https://musicbrainz.org/).

- **Look up genres** checks artists in your loaded music history, prioritizing the artists that account for the largest share of your listening time.
- The lookup targets artists covering approximately **90% of your music listening time**.
- Up to three available MusicBrainz tags are used for each artist. An artist's listening time is split evenly across those tags so the same listening time is not counted multiple times.
- See your leading genres and the leading genre by year or month.
- Select a genre to see the top songs associated with it.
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
- The Overview's **Ignore plays under 30 s** filter is optional and only changes the current analysis; it does not edit your Spotify export. Discover has its own 30-second qualifying-play rules.
- Results reflect the files you load. If you only load part of your export, the statistics will only represent that portion.

## Links

- **Website:** https://jaydenlai7-a11y.github.io/Spotify-listening-history/
- **GitHub repository:** https://github.com/jaydenlai7-a11y/Spotify-listening-history
- **Spotify Account Privacy:** https://www.spotify.com/account/privacy/
- **Spotify — Understanding your data:** https://support.spotify.com/article/understanding-your-data/
- **MusicBrainz:** https://musicbrainz.org/

#!/bin/zsh
cd ~/_desk/J6418/comp
for h in astrumspace HistoryoftheUniverse SEA kurzgesagt melodysheep; do
  yt-dlp --ignore-errors --skip-download --playlist-end 25 \
    --break-match-filters "upload_date>=20261119" \
    --print "%(playlist_channel_id)s	%(id)s	%(upload_date)s	%(duration)s	%(view_count)s	%(title)s	%(webpage_url)s" \
    --write-thumbnail --convert-thumbnails jpg -o "thumbnail:thumb/$h/%(upload_date)s_%(id)s.%(ext)s" \
    "https://www.youtube.com/@$h/videos" > $h.tsv 2> $h.log
  echo "$h exit $?" >> exits.txt
  sleep 5
done
date -u +%FT%TZ > fetched_at.txt

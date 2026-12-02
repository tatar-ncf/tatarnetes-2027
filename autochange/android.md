# Android: daily wallpaper

Unpack the phone month ZIP into a folder. A launcher with folder rotation or an
app such as Wallpaper Changer can rotate it daily: select that folder, sort by
filename ascending, disable shuffle, and set a one-day interval. Start with the
image for today's date; simple rotation does not catch up after missed days and
may wrap at the end of a month. Replace the folder each month or merge all 12
phone ZIPs into one `phone/` folder.

For exact dates, use Tasker or MacroDroid: trigger daily at **00:01**, format the
current local date as `yyyy-MM-dd`, build
`/storage/emulated/0/Pictures/tatar-2027/phone/<date>.png`, check that the file
exists, then set it as the wallpaper. In Tasker, use **Parse/Format DateTime**
with **Output Format** `yyyy-MM-dd` and an output variable such as `%sheetdate`,
then **Set Wallpaper** with that variable in the filename. Choose Home Screen
and/or Lock Screen where the device supports it. Grant access to the image
folder and allow the chosen app to run in the background.
[Tasker's Set Wallpaper action](https://tasker.joaoapps.com/userguide/en/help/ah_set_wallpaper.html).

Clamp dates before 2027 to `2027-01-01` and after 2027 to `2027-12-31`, or disable
the automation outside the year. On a missing file, keep the current wallpaper.

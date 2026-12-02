# Slack emoji pack

The archive `out/slack-emoji.zip` holds 26 emoji: 22 static PNG files and four looping GIFs (`samovar-loading`, `tubeteika-party`, `koresh-rip-kamzol`, `chuvash-peek`). Every file is 128×128 and smaller than 128 KB, so Slack accepts it as is. The file name becomes the emoji name, which is why all names are in Latin letters.

## Upload

1. Unpack `slack-emoji.zip`.
2. In Slack, open any message field, click the smiley icon and choose **Add Emoji** (or go to `https://<workspace>.slack.com/customize/emoji`).
3. Click **Upload image**, select one file and keep the suggested name. Repeat for every file.
4. If workspace settings allow only admins to add emoji, send the archive to an admin.

Slack has no bulk upload in its interface. For a whole pack, an admin can use a browser extension such as Neutral Face Emoji Tools, which uploads all selected files in one go and names each emoji after its file.

## Names

| Emoji | Meaning |
|---|---|
| `:samovar-loading:` | boiling samovar instead of a spinner |
| `:tubeteika-party:` | a dancing tiubeteika, like the party parrot |
| `:koresh-rip-kamzol:` | a köräsh wrestler tears his kamzol |
| `:chuvash-peek:` | the Chuvash neighbour peeks in from the edge |
| `:ashadynmy:` | "have you eaten?" |
| `:chay-eshtenme:` | "had your tea?" |
| `:abi-oomkilled:` | fed by Äbi until OOM |
| `:minem-kazanda-pesha:` | "it's cooking in my cauldron", works on my machine |
| `:echpochmak-quorum:` | three corners vote |
| `:chakchak-deadlock:` | chak-chak stuck together and locked |
| `:zilant-fire:` | production is on fire |
| `:shurale-chaos:` | chaos engineering |
| `:su-anasy-secret:` | the water spirit keeps the secrets |
| `:chay-vakyty:` | tea time |
| `:ayda:` | "let's go" |
| `:rakhmat:` | "thank you" |
| `:yuk:` | "no" |
| `:aybat:` | "good", LGTM |
| `:proshchanie-v-prihozhey:` | a goodbye in the hallway that takes an hour |
| `:kolga-upgrade:` | climbing the greased pole for the rooster |
| `:chulmak-debug:` | a clay jug under the magnifying glass |
| `:ichigi-boot:` | boot |
| `:kystybyi-sidecar:` | sidecar |
| `:balesh-monolith:` | monolith |
| `:gubadia-stack:` | layered stack |
| `:atach-release:` | the rooster crows a release |

## Rebuild

```sh
python3 build.py slack
```

Sources live in `src/slack.py`; the preview is `out/preview-slack.png`.

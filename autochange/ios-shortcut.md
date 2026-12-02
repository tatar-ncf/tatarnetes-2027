# iPhone: daily wallpaper with Shortcuts (iOS 17/18)

First create a **Photos** Lock Screen in iOS and select it as the target in the
wallpaper action. Other Lock Screen types may reject a replacement photo.

Create a shortcut named **Tatar 2027** with these English actions:

1. **Date**, set to **Current Date**.
2. **Format Date**: input Current Date, Date Format **Custom**, Format String
   `yyyy-MM-dd`. Use the Gregorian calendar and an English locale if your
   device uses another calendar. Lowercase `yyyy` is the calendar year.
3. **Text**: `https://YOUR-HOST/phone/` + the **Formatted Date** variable + `.png`.
   For example, `https://YOUR-HOST/phone/2027-01-01.png`.
4. **Get Contents of URL**: input Text, method **GET**.
5. **Set Wallpaper Photo** (search for “Set Wallpaper”): use the downloaded
   image, choose your Photos wallpaper and **Lock Screen** and/or **Home Screen**.
   Expand the action and turn **Show Preview** off. Adjust crop/zoom to keep
   the calendar legible. Run once manually and grant requested permissions.

In **Automation → + → Time of Day**, choose **00:01** (12:01 AM), **Daily** and
**Run Immediately**. Tap **Next** and select **Tatar 2027**; if shown a blank
editor, add **Run Shortcut** and select it. Disable **Notify When Run** if desired.
Apple documents the available [automation triggers](https://support.apple.com/guide/shortcuts/add-automations-apdfbdbd7123/ios).

Host the extracted `phone/2027-MM-DD.png` files on GitHub Pages or another HTTPS
static host. Merge all month ZIPs into the same `phone/` folder; dates are unique.
Include a repository prefix in the URL if your Pages site has one. The URL must
return an image directly, not a GitHub file-view page. No site is published by
this pack. Test one URL in Safari before enabling the automation.

For an offline alternative, place the images in **iCloud Drive → Shortcuts →
tatar-2027 → phone**. Replace steps 3–4 with **Get File from Folder**: folder
**Shortcuts**, path `tatar-2027/phone/` + Formatted Date + `.png`. The action reads
“Get file from Shortcuts at path …”. Use the fixed path, not a file picker, and
keep the files downloaded locally. Feed that file into **Set Wallpaper Photo**.

These images cover 2027 only. Enable the automation on 1 January and disable it
after 31 December, or add **If** checks before Format Date that substitute
1 January 2027 before the year and 31 December 2027 after it. A missing file or
failed download should stop the shortcut and leave the current wallpaper intact.

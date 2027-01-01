# How to use Kaft

This guide is for Kaft 1.2.7. Haven't installed it yet?
[Find your reader](../README.md#downloads) and follow the steps next to it.

Kaft works the same way everywhere, but some steps depend on your reader. Then
we say which of these two groups the step is for:

- **Small readers:** Metalio E-Ink 4 Plus, Xteink X4 Pro, Metalio E-Ink 4, EEGO
  Reader A4, M5Stack Paper Mono, BOOX Picco and Seeed reTerminal Sticky.
- **Kindle, Kobo and others:** everything else, including PocketBook,
  reMarkable, Android and Linux.

In this guide:
[Add books](#add-books) ·
[Find your way around](#find-your-way-around) ·
[The sleep screen](#the-sleep-screen) ·
[Sync your place](#sync-your-place-between-readers) ·
[Update Kaft](#update-kaft) ·
[When something goes wrong](#when-something-goes-wrong)

## Add books

New books show up in the Library, under **Unread**.

Small readers open EPUB and plain text files. Kindle, Kobo and the others also
open PDF, MOBI, FB2, comics (CBZ) and more. Books with copy protection, such as
most books from the Kindle store, don't open in Kaft.

### On small readers

Tap **+** at the top of the Library and choose how:

- **USB drive.** Connect the reader to your computer with a cable that carries
  data. The memory card shows up as a drive, which can take up to 30 seconds.
  Copy your books to it and eject the drive. The Seeed reTerminal Sticky doesn't
  have this.
- **Join a network.** For sending books over Wi-Fi. Once the reader is
  connected, it shows an address and a code to scan. Open that on a phone or
  computer on the same Wi-Fi, and upload your books there.
- **Create hotspot.** The same, without a Wi-Fi network nearby. The reader makes
  its own network, called `CrossPoint-Reader`, and your phone or computer joins
  that.

You can also take the memory card out and copy books to it with a computer.

### On a Kindle

1. In the Library, tap **+** and then **USB drive**.
2. Connect the Kindle to your computer with a cable that carries data. A drive
   called "Kaft" shows up.
3. Copy your books to it and eject the drive. Kaft adds the books to the Library.

**Can't find USB drive under +?** Then copy the books this way:

1. In Kaft, open **Settings** and tap **Exit Kaft** at the top.
2. Connect the Kindle to your computer and copy your books to its `books`
   folder. Make that folder if it isn't there.
3. Unplug the Kindle and start Kaft again.

Newer Kindles don't show up in Finder on a Mac this way. You need an app that can copy
files to them, such as [OpenMTP](https://github.com/ganeshrvel/openmtp).

### On a Kobo and other readers

If you see **USB drive** under **+** in the Library, start it there and
connect the cable. When you're done, eject the drive on your computer before you
unplug the cable. If you don't, leave Kaft with **Settings > Exit Kaft** and
copy books the way you normally do on that device.

### From Calibre or an online catalog

Both are under **+** on every reader:

- **Calibre** sends books from your computer over Wi-Fi. Small readers need the
  CrossPoint Reader plugin in Calibre, and show the steps on the screen.
- **OPDS browser** downloads books from an online catalog. Add the catalog's
  address once, then tap it to look for books.

## Find your way around

The first time you start Kaft, **Welcome to Kaft** explains the most important
swipes and holds. It shows up once. Here is the whole list.

### On every screen

| Do this | What happens |
|---|---|
| Swipe down from the top edge | Opens the control panel, with the light, inverted colors and sleep |
| Swipe up from the bottom edge | Takes you back to the Library. From Unread or Finished, it takes you to Reading |
| Swipe right from the left edge, in menus and settings | Goes back |
| Tap outside a menu, or swipe it down | Closes it |

### In the Library

| Do this | What happens |
|---|---|
| Tap a book | Opens it |
| Press and hold a book | Lets you mark it as finished, put it in a series, hide it, see its details or remove it |
| Tap beside the cover, on Reading | Shows the next or previous book you're reading |
| Swipe up or down along the sides, on Reading | Changes the light: brightness on the left, warmth on the right, as in a book |
| Swipe up or down, on Unread and Finished | Scrolls, as long as you don't start at the bottom edge |
| Tap a stack of covers | Opens the series |

**Remove from device** deletes the book right away, without asking. To only take
it out of sight, use **Hide from library**.

**To rate a book,** use the stars you see when you finish it. Or press and hold
the book later and open **Book details**. Tap a star, and tap it again for half a
star less. To take the rating away, tap the first star until it's empty.

**To see a book's chapters** without opening it, tap **Chapters** in **Book
details**.

### Make everything smaller or larger

Choose a size in **Settings > Display > Scale**, from XS to XL. The text in your
books keeps its own size. Of the small readers, only the Metalio E-Ink 4 Plus and
Xteink X4 Pro have this.

### In a book

| Do this | What happens |
|---|---|
| Tap the right side, or swipe left | Next page |
| Tap the left side, or swipe right | Previous page |
| Tap the middle | Opens the menu, with the font, spacing, chapters and more |
| Hold a word | Look it up, save it as a clipping or add a bookmark |
| Hold a word, then drag | Selects more text |
| Swipe up or down along the left side | Makes the light brighter or dimmer, down to off |
| Swipe up or down along the right side | Makes the light warmer or cooler. Does nothing while auto warmth is on or the light is off |

To turn off the swipes along the sides, also on Reading, open the menu and go to
**Advanced settings > Side swipes**.

To change where you tap, open the menu and go to **Advanced settings > Page
turning > Tap targets**.

To look up words you need a dictionary. On Kindle, Kobo and others, download one
under **Advanced settings > Dictionary**. On small readers, copy one to the
memory card first: [here is how](https://github.com/maxvoltar/kaft-crosspoint/blob/theme/docs/dictionary.md).

### Buttons

If your reader has buttons to turn pages, they work too. Choose what each button
does in **Settings > Controls > Button mapping**.

## The sleep screen

The reader goes to sleep by itself when you don't use it for a while. To do it
yourself:

- **Small readers:** hold the power button for a moment, and hold it again to
  wake the reader. On the M5Stack Paper Mono, press it once instead.
- **Kindle, Kobo and others:** press the power button, as always.
- **Most readers:** swipe down from the top and tap **Sleep device**.

Choose what you see in **Settings > Display > Sleep screen**:

- **Book cover** shows the book you're reading. **Tiled** shows the whole cover
  and fills the edges with mirrored copies, **Fill** makes it fill the screen,
  and **Fit** shows the whole cover and leaves the edges empty. A new Kaft
  starts with Fill.
- **Clock** shows the time, with the book's cover inside the digits if you like.
  It updates every minute and uses a little more battery. Only on the Metalio
  E-Ink 4 Plus, Xteink X4 Pro, Kindle and Kobo.
- **Your own picture** shows a picture you choose. On small readers, put several
  in a folder called `sleep` on the memory card and choose one of them. You then
  get a random one each time.
- **Leave the page as it is** keeps the page you were on.

How soon the reader goes to sleep is in **Settings > Display > Time to sleep**.

**No clock on a small reader?** The time has to be set first. Join a Wi-Fi
network and it sets itself, or set it in **Settings > System > Clock**.

**A Kindle with ads** decides for itself what the sleep screen shows. Kaft can't
change that until the ads are removed.

## Sync your place between readers

Progress sync remembers where you are in a book, so you can go on reading on
another reader. It needs Wi-Fi and a free account.

### Set it up

1. Open **Settings > Progress sync**.
2. Tap **Server** and choose **CrossPoint Sync**. The KOReader server has been
   down on and off since August 2026. Do you have your own server? Choose
   **Custom** and fill in its address.
3. Fill in a username and password.
4. Tap **Create account** the first time. On your next readers, choose the same
   server, fill in the same name and password, and tap **Sign in**.

Once you're signed in, the first row shows the server and your username. To
change them, tap **Sign out** first.

Update every reader to Kaft 1.2.1 or newer first, so that they recognize the same
books. Did you change **Match books by**, under **Advanced**? Set it back to
**File contents**.

Put the exact same file of a book on each reader. Two versions of one book count
as two different books.

### Use it

With the book open, open the menu and tap **Navigation > Sync progress**. Do
this on the reader you stop on, and then on the one you go on with.

- **Small readers** go to the furthest place by themselves. They only ask when
  they can't tell which one that is.
- **Kindle, Kobo and others** ask. **Use the other device's place** takes you
  to the place from the other reader. **Keep this device's place** keeps the
  place you're at and sends it.

To send your place when the reader goes to sleep, turn on **Sync on sleep** in
**Settings > Progress sync**.

### Finished books and ratings

If you're signed in to CrossPoint Sync, Kaft also tells it when you finish a book,
mark it as finished or unread, and give it stars. KOReader's server and your own
server don't get these.

- **Small readers** send them the next time they sync. With **Sync on sleep** on,
  that's also when the reader goes to sleep.
- **Kindle, Kobo and others** send them after a few seconds if Wi-Fi is on.
  Otherwise they go along the next time you're connected.

Your other readers don't take over the stars or the finished mark. The book's
title and author go along if **Send book details** is on. You can turn that off
in **Settings > Progress sync > Advanced**.

## Update Kaft

1. Charge the reader, or connect it to power.
2. Open **Settings > System > Check for updates**. The reader needs Wi-Fi.
3. If there is a new version, tap **Download and install** and leave the reader
   alone until Kaft is back. Before 1.2.6, that button is called **Update**.

This works on small readers, Kindle, Kobo, PocketBook, reMarkable, Cervantes and
Bookeen. Your books, your place in them and your settings stay.

**On Android and Linux,** download the new file from
[the list](../README.md#downloads) and install it over the old one.

**Do you have alpha 1 or 2 on your Kindle, Kobo or other reader?** Those can't
update themselves. Install the newest version by hand once, and after that updates come
through Settings.

What's new is on the release pages:
[small readers](https://github.com/maxvoltar/kaft-crosspoint/releases) ·
[Kindle, Kobo and others](https://github.com/maxvoltar/kaft-koreader/releases).

## When something goes wrong

### A book isn't in the Library

- Look under **Finished**, and in **Settings > Library > Hidden books**.
- Check **Settings > Library > Books folder**. Kaft only looks in that folder.
- On small readers, tap **Settings > Library > Refresh library**.

### A book looks wrong

Open the menu and tap **More actions > Clear cache**. Kaft then lays out the
book again, and you keep your place. PDFs and comics don't have this.

On small readers there is also **Settings > System > Clear reading cache**. Be
careful with that one: it forgets your place in every book.

### You see leftovers of the previous page

Set **Settings > Display > Refresh frequency** to fewer pages. The screen then
cleans itself more often, with a short flash.

### Sending books over Wi-Fi doesn't work

- Check that the reader and your phone or computer are on the same Wi-Fi.
- Turn off a VPN if you use one.
- Try the address with numbers in it if the other one doesn't open.
- Still nothing? Use **Create hotspot** or a cable.

### Sync doesn't work

- Check that both readers have the same server and username, and the same
  **Match books by** under **Advanced**.
- Check that both have the exact same file of the book.
- **Sync progress** only shows in the menu once you are signed in.

### The reader is frozen

- **Small readers:** hold the power button for a few seconds.
- **Kindle:** hold the power button until a menu or an empty screen shows. Tap
  Restart in the menu. If the screen is empty, keep holding for another 40
  seconds.
- **Kobo:** hold the power button for at least 10 seconds, then turn the reader
  on again.

### Kaft doesn't start any more

- **Small readers:** install Kaft again with a USB cable. The steps are under
  "Over USB" on [the release page](https://github.com/maxvoltar/kaft-crosspoint/releases/latest).
  Your books stay on the memory card.
- **Kindle and Kobo:** copy Kaft to the reader again, as in
  [the install steps](https://github.com/maxvoltar/kaft-koreader/blob/main/doc/kaft/testing.md).
  Choose to merge the folders, or you lose your settings.

### You want to go back to what you had

- **Small readers:** see "Go back" on
  [the release page](https://github.com/maxvoltar/kaft-crosspoint/releases/latest).
- **Kindle, Kobo and others:** see
  [Go back to KOReader](https://github.com/maxvoltar/kaft-koreader/blob/main/doc/kaft/testing.md#go-back-to-koreader).

### Tell us about it

[Report a problem](https://github.com/maxvoltar/kaft/issues/new/choose) and
mention:

- your reader's exact name
- the version, in **Settings > System > About**
- what you did, what you saw and what you expected
- a photo of the screen, if it helps

Did Kaft crash? Then add its report. On small readers that is
`crash_report.txt` on the memory card. On a Kindle or Kobo it is `crash.log` in
the `koreader` folder. A report can contain book titles and folder names, and
everyone can read what you post, so have a look at it first.

"It works fine on my reader" helps too, above all on a reader that
[nobody has tried yet](../README.md#downloads).

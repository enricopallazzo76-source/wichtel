# Vision

## What this is

A small, personal website that works as the **reveal of a present**.

The present: **tickets to the ADAC Nürburgring Classic, Sunday 13 June 2027**
(https://nuerburgringclassic.de/). The tickets are already bought.

The website is the wrapping paper. The person opening it should feel like they
are getting into a classic car, turning the key, and driving off towards the
surprise.

## About the event

- ADAC Nürburgring Classic, a historic motorsport "race festival" at the Nürburgring in the Eifel, Germany.
- The 2027 edition runs **11-13 June 2027** (Friday to Sunday). Our day is **Sunday 13 June 2027**.
- 2027 is the jubilee year: 100 years of the Nürburgring, 100 years of the ADAC Eifelrennen (first race in 1927), and 10 years of the ADAC Nürburgring Classic.
- Programme (per the official site): pre-war racing cars (Racing Origins), formula classes (Boss GP, Historic F3, Historic Monoposto Racing), and touring cars from the 70s to 90s (Tourenwagen Golden Ära, Kampf der Zwerge, Youngtimer Trophy, Historic Championship), plus classic cars on track and in the paddock.
- The programme is still marked as preliminary on the official site, so check it again closer to the date.

## The experience

The site is two steps.

### Step 1: Turn the key (start page)

- One screen, one thing to do: **turn the key / ignition of a classic car**.
- Centered on every device (iPhone 15/16 and a 16" MacBook Pro are the reference devices).
- Pressing it should feel like starting a classic car: a key turning, an engine that catches and settles into an idle. Sound, animation and wording are still open (see questions below).
- The current placeholder is a "💋 Kiss me Darling" button. It gets replaced by this step.

### Step 2: The reveal (what's inside)

- Shown after the ignition.
- Reveals the present: the Nürburgring Classic and the Sunday, 13 June 2027 tickets.
- Possible content: event name and date, a short personal message, a countdown to the day, and a link to the official site.
- The page currently says "more to follow" as a placeholder.

## Principles

- **Simple and quick.** One page, two steps, no login, no menus.
- **Works everywhere.** Mobile first. Needs to look good on iPhone and on a large laptop screen.
- **Free hosting.** Streamlit Community Cloud, public URL https://wichtel.streamlit.app/. Streamlit puts the app to sleep after 12 hours without a visit, and the first visitor then has to wake it.
- **No secrets in the repo.** The GitHub repo is public. Don't commit ticket PDFs, QR codes, barcodes or order numbers. Show the tickets as a description or a safe image only.

## Open questions

1. **Language of the site:** English, German, or both?
2. **Ignition feel:** Only visual (key turn animation), or with engine sound too? Browsers only play sound after a click, so the button press is a good trigger for it.
3. **Which classic car?** A specific model (for example a car that fits the recipient), or a generic dashboard and key?
4. **What goes in the reveal:** Just text, or also a countdown, a photo, a personal message, travel and hotel info?
5. **Who is it for, and when is it opened?** This affects tone and whether the countdown is useful.
6. **Should the recipient be able to see the real tickets in the app?** If yes, we need a way that doesn't expose them publicly (see the principle about secrets).

## Next step

Build the start page (Step 1, the turn key / ignition).

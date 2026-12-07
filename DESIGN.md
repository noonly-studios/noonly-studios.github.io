---
name: Guideco Leonida (website)
description: The app's Sunset Material 3 identity carried onto a one-page store site and its plain legal pages.
colors:
  magenta: "#C2338F"
  coral: "#F2706A"
  orange: "#FFAA55"
  peach: "#FFF4EA"
  pink: "#FFB3AF"
  brick: "#A63839"
  ink: "#2A0A1E"
  night: "#16111B"
  night-2: "#221E28"
  night-line: "#38333E"
  phone-frame: "#0E0B12"
  lilac: "#E9DFEE"
  lilac-2: "#CFC2DA"
  paper: "#FFF7FF"
  on-paper: "#1E1A24"
  plum: "#4C4357"
  white: "#FFFFFF"
typography:
  display:
    fontFamily: "Anton, Roboto Flex, sans-serif"
    fontSize: "clamp(42px, 5.3vw, 84px)"
    fontWeight: 400
    lineHeight: 0.98
    letterSpacing: "0.005em"
  headline:
    fontFamily: "Anton, Roboto Flex, sans-serif"
    fontSize: "clamp(44px, 5.6vw, 84px)"
    fontWeight: 400
    lineHeight: 1
  title-display:
    fontFamily: "Anton, Roboto Flex, sans-serif"
    fontSize: "30px"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "0.01em"
  caption-number:
    fontFamily: "Anton, Roboto Flex, sans-serif"
    fontSize: "25px"
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: "0.01em"
  title:
    fontFamily: "Roboto Flex, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.3
  lead:
    fontFamily: "Roboto Flex, system-ui, sans-serif"
    fontSize: "clamp(18px, 1.5vw, 21px)"
    fontWeight: 400
    lineHeight: 1.45
  body:
    fontFamily: "Roboto Flex, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Roboto Flex, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 700
    lineHeight: 1.3
rounded:
  focus: "6px"
  icon-sm: "10px"
  icon: "12px"
  button: "16px"
  icon-lg: "24px"
  screen: "27px"
  phone: "34px"
  pill: "999px"
spacing:
  gutter: "clamp(16px, 4.4vw, 64px)"
  rail-gap: "clamp(20px, 2vw, 32px)"
  section-y: "clamp(80px, 10vw, 136px)"
  column-max: "1240px"
  read-column: "46rem"
components:
  button-play:
    backgroundColor: "{colors.night}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.button}"
    padding: "12px 20px"
    height: "52px"
  button-soon:
    textColor: "{colors.white}"
    rounded: "{rounded.button}"
    padding: "12px 20px"
    height: "52px"
  button-soon-on-sunset:
    textColor: "{colors.ink}"
  nav-btn:
    backgroundColor: "{colors.night}"
    textColor: "{colors.white}"
    rounded: "{rounded.pill}"
    size: "40px"
  lang-switch-current:
    backgroundColor: "{colors.white}"
    textColor: "{colors.magenta}"
    rounded: "{rounded.pill}"
    padding: "4px 9px"
  lang-switch-current-footer:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.night}"
  phone:
    backgroundColor: "{colors.phone-frame}"
    rounded: "{rounded.phone}"
    padding: "7px"
  legal-card:
    backgroundColor: "{colors.white}"
    textColor: "{colors.on-paper}"
    rounded: "{rounded.icon}"
    padding: "16px 20px"
---

# Design System: Guideco Leonida (website)

## Overview

**Creative North Star: "The Store Strip, Made Physical"**

The site is not a new world. It is the Android app's Sunset Material 3 identity (magenta into coral into orange, the near-black app surface, brick as the light-theme primary, Anton over Roboto Flex) carried onto the web. The real app screens carry the page: they sit in near-black phone frames on a sunset ground, captioned by a big Anton number and one bold line, exactly like the store screenshots. Everything around them is there to frame those screens, state the facts plainly, and send the visitor to Google Play.

The page moves through four grounds in a fixed order: magenta hero with the sunset rising behind the phones, the dark app surface for the feature list, paper for the offline and privacy promise, and the full sunset band for the closing call to action, ending on a darker-than-night footer. Density is generous; headlines are loud and condensed, body text is calm and readable. The legal pages (`/privacy/`, `/support/`) are a Read-mode variant of the same world: one narrow column, light or dark by system preference, the sunset reduced to a 6px strip at the top.

Confirmed rejections, from PRODUCT.md's brand commitments: no game key art, logos or official imagery; no invented ratings, reviews or download counts.

**Key Characteristics:**
- Real app screens in near-black phone frames are the hero material, never mockups or illustrations.
- Anton for every headline and every number; Roboto Flex for everything read.
- Sunset gradients are structural grounds, not decoration on components.
- White text only ever sits on magenta or dark grounds; the coral-to-orange end carries ink.
- Soft, negative-spread drop shadows under objects that physically float (phones, icons, the primary button).

## Colors

A warm sunset spectrum over a violet-tinted near-black, with one paper ground and one brick accent borrowed straight from the app's light theme.

### Primary
- **Sunset Magenta** (magenta): the hero ground behind all white text, the browser theme color, the scrollbar thumb, and the gradient's start. It darkens slightly toward the rail (stops `#C43A7D` at 55% and `#C43C6E` at 100%) so the caption row stays on magenta.
- **Sunset Coral** (coral) and **Sunset Orange** (orange): the lower half of the sunset. They run behind the phones in the rail and across the closing band (115deg, from a hot pink `#E85A74` through coral to orange). Never under white text.

### Secondary
- **Brick** (brick): the app's light-theme primary. On paper only: the privacy-band subheads, the privacy link, the focus ring inside light sections, and the legal pages' link and accent color in light mode.
- **Blush Pink** (pink): the app's dark-theme primary. Feature-list headings on night, text selection background, and the legal pages' accent in dark mode.

### Tertiary
- **Peach** (peach): small supporting lines on magenta (the "Unofficial fan app · Free with ads" line, the rail's "8 to go" remainder) and the default focus ring on dark grounds.

### Neutral
- **App Night** (night): the app's dark surface. Feature section ground, primary button fill, and rail control buttons (at 85% opacity, solid on hover).
- **Night Raised** (night-2): the dark legal-page card surface.
- **Night Line** (night-line): 1px dividers and borders on dark grounds (feature rows, the "Also" row, footer rule, footer language switch).
- **Phone Black** (phone-frame): the bezel of every phone frame, a step darker than night so screens in dark mode still read as a device.
- **Ink** (ink): text on the coral/orange sunset band and on selection highlights.
- **Lilac** (lilac) and **Lilac Mist** (lilac-2): body text on night, and secondary text on night (feature descriptions, footer copy). Both are the app's dark-theme on-surface pair.
- **Paper** (paper): the privacy band and the light legal-page background (the app's light background).
- **Paper Ink** (on-paper) and **Plum** (plum): primary and secondary text on paper.
- **White** (white): headlines and links on magenta and night, the current-language pill on magenta.

### Named Rules
**The White-Stays-On-Magenta Rule.** White text sits on magenta or night, never on coral or orange. Where the sunset continues below text, it starts only below the caption row (`top: lane + caption + 24px`), and the closing band switches its text to ink.

**The Borrowed Palette Rule.** Every hue comes from the app's Color.kt. New colors are not invented for the web; a new need is met by an existing app role.

## Typography

**Display Font:** Anton (with Roboto Flex, sans-serif), self-hosted, weight 400 only
**Body Font:** Roboto Flex (with system-ui, sans-serif), self-hosted variable 400–700

**Character:** Anton is condensed, loud and poster-like, the app's own headline face, used big and tight. Roboto Flex does all the reading at a comfortable 17px with bold weights carrying emphasis instead of size.

### Hierarchy
- **Display** (Anton 400, clamp(42px, 5.3vw, 84px), 0.98): the hero headline, two lines, balanced.
- **Headline** (Anton 400, clamp(44px, 5.6vw, 84px) to clamp(48px, 6.4vw, 92px), 1.0): section headings ("What's inside", the privacy promise); the closing line uses a smaller clamp(36px, 4.6vw, 68px)/1.02 with an 18ch measure.
- **Title, display** (Anton 400, 30px, 1.1, 0.01em): feature-list headings in blush pink.
- **Caption number** (Anton 400, 25px, 1.05): the number-led title over each phone ("4,000+ locations").
- **Title** (Roboto Flex 700, 20px, 1.3): subheads on paper, in brick.
- **Lead** (Roboto Flex 400, clamp(18px, 1.5vw, 21px), 1.45): the hero paragraph, max 560px.
- **Body** (Roboto Flex 400, 17px, 1.55): all running text; feature descriptions capped at 60ch, privacy facts at 46ch (18px).
- **Label** (Roboto Flex 700, 15px, 1.3): the caption line under each number, the counter, button text (17px).

### Named Rules
**The Numbers-In-Anton Rule.** Every quantity the page promises (190+, 4,000+, 480+, 55, 60+, 800+) is set in Anton. Numbers are the proof; they get the display face.

**The One Display Face Rule.** Anton never drops below 21px (the narrow-screen wordmark) and never sets body copy; Roboto Flex never sets a headline.

## Layout

Content sits in a 1240px column with a fluid gutter (clamp(16px, 4.4vw, 64px)) on every section. Sections breathe with 80–140px vertical padding, fluid with viewport width.

The hero is a three-row grid: brand bar, intro (headline left at 1.1fr, pitch right at 1fr, bottom-aligned), and the rail. On screens at least 900×760 without reduced motion, the hero pins at 100svh and vertical scroll translates the rail sideways; the page's height grows by exactly the rail's overflow. Card width in that mode derives from available height so the phones always fit the viewport. Everywhere else the rail is a native horizontal strip with mandatory scroll-snap, cards at min(72vw, 280px), and prev/next buttons.

Feature list: three columns, two below 900px, one below 600px. Privacy band: 1.25fr / 1fr, one column below 600px. Closing band: icon, line and buttons on the left, a tilted phone pair on the right; the pair drops below 600px. Below 480px, buttons go full width and the brand bar tightens.

Legal pages use a single 46rem column with 16px side padding.

## Elevation & Depth

Depth comes from grounds first (magenta, night, paper, sunset, footer) and from soft drop shadows only under things that would physically float. Shadows are dark, long and negatively spread so they pool beneath an object instead of haloing it. Phone frames add a 1px inner top highlight to read as hardware.

### Shadow Vocabulary
- **Phone** (`0 26px 40px -18px rgba(0,0,0,.6), 0 2px 0 rgba(255,255,255,.08) inset`): every phone frame.
- **Primary button** (`0 10px 24px -10px rgba(0,0,0,.7)`; hover `0 16px 30px -12px rgba(0,0,0,.75)`): the Google Play button.
- **App icon, large** (`0 18px 34px -16px rgba(0,0,0,.6)`): the closing-band icon.
- **App icon, small** (`0 4px 12px -4px rgba(0,0,0,.45)`): the brand-bar icon.

### Named Rules
**The Only-What-Floats Rule.** Shadows belong to phones, app icons and the primary button. Text, dividers, list rows and legal cards stay flat.

## Shapes

Rounded Material 3 Expressive geometry, taken from the app: generous radii on everything a finger would touch (16px buttons), full pills for the language switch and round 40–44px icon buttons, and device-true radii on phones (34px bezel, 27px screen). App icons follow the launcher squircle feel at 10–24px depending on size. Dividers are hairlines (1px night-line); the one dashed stroke (2px) marks the not-yet-available App Store pill as a placeholder. The closing band's two phones tilt -8deg and 7deg; nothing else rotates.

## Components

### Buttons
- **Shape:** rounded rectangle (16px), 52px minimum height, 12px 20px padding, 22px inline SVG icon with a 10px gap.
- **Primary (Google Play):** night fill, white bold text, soft drop shadow.
- **Hover / Focus:** lifts 2px with a deeper shadow over 0.25s cubic-bezier(.16, 1, .3, 1); returns on press. Focus is a 3px peach outline at 3px offset (brick on paper and sunset grounds).
- **Coming soon pill:** not a button. Transparent, 2px dashed border (white at 75% on magenta, ink at 70% on sunset), weight 600, default cursor.

### Navigation
- **Brand bar:** app icon plus the wordmark in Anton (26px), text links in Roboto Flex 600 with underline on hover, and the language switch.
- **Language switch:** a 1.5px pill outline holding EN/DE/FR/ES at 13px bold, 0.06em tracking; the current language is a filled pill (white with magenta text on the hero, lilac with night text in the footer).
- **Rail controls:** round 40px buttons, night at 85% opacity, chevron SVGs; disabled at 35% opacity. The counter reads "1 / 9" in tabular figures with the remainder in peach.

### Phone frame (signature)
A near-black bezel (7px padding, 34px radius) holding a real 600×1339 app screen at 27px radius, with the phone shadow. Captioned above by a number in Anton and one bold Roboto Flex line. Used in the rail and the closing pair; always real screens, never placeholders.

### Feature list
Rows separated by a 1px night-line top border, a blush-pink Anton title, lilac-mist body, and an optional orange-tinted note line (`#FFB688`) for caveats.

### Legal card (Read mode)
Surface fill (white on paper, night-2 in dark mode), 1px border (lilac-2 / night-line), 12px radius, 16px 20px padding, flat.

## Do's and Don'ts

### Do:
- **Do** take every color from the app's Sunset palette in Color.kt and every face from Type.kt (Anton, Roboto Flex).
- **Do** show real app screens in the phone frame (7px bezel, 34px / 27px radii) with a number-led Anton caption.
- **Do** keep white text on magenta or night, and switch to ink (#2A0A1E) on the coral-to-orange band.
- **Do** use the soft negative-spread shadows only on phones, app icons and the primary button.
- **Do** keep the legal pages plain: one 46rem column, system light/dark, the sunset only as the 6px top strip.
- **Do** respect reduced motion: no transitions when it is set.
- **Don't** capture vertical scrolling. The rail only moves on horizontal gestures and its buttons.

### Don't:
- **Don't** use game key art, logos or official imagery anywhere; the app's own screens and icon are the only imagery.
- **Don't** put white text on coral or orange.
- **Don't** set body text or small labels in Anton, or headlines in Roboto Flex.
- **Don't** use hard offset shadows, glows or shadows on flat text and rows.
- **Don't** put tracked uppercase kickers above headlines; the only uppercase label is the footer's disclaimer heading.
- **Don't** add ratings, review stars, download counts or testimonials that do not exist.

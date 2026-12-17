# Emergency Wallet Card Maker

A one-page tool for making a printable, foldable emergency wallet card, like the household preparedness cards governments recommend for cyber attacks and long outages.

Open the site, pick your banks and card companies from the list, fill in your contacts, pharmacy, doctor and insurance, then download the PDF or print. You get two Letter-size pages:

1. **Home sheet**: the full plan for the fridge or your emergency supplies, with every account you ticked, household members, what to do when systems go down, and a kit checklist.
2. **Wallet cards**: two copies of a card that folds once to credit-card size, with the numbers you'd need if your phone is dead or can't connect. One for your wallet, one for the car or a go-bag.

Household members can each get their own wallet card, or a simpler kid's card with who to call and what to do if they're lost. Anything left blank prints as a line to fill in by pen. This follows FEMA's advice to carry a copy of your family communication plan and post one at home.

- Nothing you type is sent anywhere. Turn on **Remember on this device** to keep it on that phone or computer only; turn it off to erase it.
- Works offline once you've opened it, so it's there during an outage.
- The wallet page has a 1-inch box to check the print scale before you cut.
- Optional lines for a landlord, car insurance or roadside help, water, internet and a vet.
- Health insurance picker with main member services numbers for Medicare, NC Medicaid and its health plans, TRICARE, the VA, Aetna, Blue Cross NC, Cigna, Humana and UnitedHealthcare, plus an optional second insurance (like a Medicare supplement). The number on your member card always wins.
- **Check** links next to every bank go to that company's own contact page.
- **Add to calendar** saves a twice-a-year reminder (when the clocks change) to check your kit and reprint.
- Phone numbers format as you type (919-555-0123).
- Bank and card numbers are each company's main customer service line, checked in December 2026. The number on the back of your own card is always the one to trust.
- Leave off member IDs and account numbers. If the card is lost, they could be misused.

## Files

- `index.html`: the whole app
- `sw.js`: offline support (bump `VERSION` when files change)
- `fonts/`: Inter, bundled so the page looks the same everywhere and works offline (SIL Open Font License, `fonts/OFL.txt`)
- `tools/check-layout.py`: run with `python3 -m http.server 8765` going; it checks for text that overlaps other text, spills out of its box, or runs off screen at 10 screen widths, light and dark
- `apple-touch-icon.png`, `icon-*.png`, `manifest.webmanifest`: Home Screen icons for iPhone and Android, and the tab icon
- `js/jspdf.umd.min.js` (jsPDF 2.5.1, MIT) and `js/html2canvas.min.js` (html2canvas 1.4.1, MIT): used only to build the PDF

## Accessibility and Phones

Checked against WCAG 2.2 AA with axe-core (no violations) in light and dark mode at iPhone SE, iPhone 14 and Pixel 7 sizes, at 320px wide and in landscape. Every field has a label, the page works by keyboard alone, status messages are announced to screen readers, and inputs use 16px text so iPhone doesn't zoom in. On phones, Download PDF opens the share sheet (Save to Files, Print, or another app) where the phone supports it, and downloads the file otherwise.

## Header

A slim "Be Ready" bar appears once the title scrolls away. It shows which step you're on, with Help (questions and answers) and Share buttons. Tap the title to go back to the top. Open the page with `?help` to show the questions straight away.

## Family or Roommates

Step 3 asks who lives with you. Family prints one home sheet for everyone. Roommates prints a House Sheet for the fridge with only shared info (people, utilities, landlord, meeting spots, where things are), a My Plan sheet with your own banks, doctor and insurance, and roommate cards with the house info filled in and blank lines for their own.

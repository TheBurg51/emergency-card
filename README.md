# Emergency wallet card maker

A one-page tool for making a printable, foldable emergency wallet card, like the household preparedness cards governments recommend for cyber attacks and long outages.

Open the site, pick your banks and card companies from the list, fill in your contacts, pharmacy, doctor and insurance, then download the PDF or print. You get two Letter-size pages:

1. **Home sheet**: the full plan for the fridge or your emergency supplies, with every account you ticked, household members, what to do when systems go down, and a kit checklist.
2. **Wallet cards**: two copies of a card that folds once to credit-card size, with the numbers you'd need if your phone is dead or can't connect. One for your wallet, one for the car or a go-bag.

Anything left blank prints as a line to fill in by pen. This follows FEMA's advice to carry a copy of your family communication plan and post one at home.

- Nothing you type is saved or sent anywhere. It stays in your browser tab.
- Phone numbers format as you type (919-555-0123).
- Bank and card numbers are each company's main customer service line, checked in December 2026. The number on the back of your own card is always the one to trust.
- Leave off member IDs and account numbers. If the card is lost, they could be misused.

## Files

- `index.html`: the whole app
- `apple-touch-icon.png`, `icon-*.png`, `manifest.webmanifest`: Home Screen icons for iPhone and Android, and the tab icon
- `js/jspdf.umd.min.js` (jsPDF 2.5.1, MIT) and `js/html2canvas.min.js` (html2canvas 1.4.1, MIT): used only to build the PDF

## Accessibility and phones

Checked against WCAG 2.2 AA with axe-core (no violations) in light and dark mode at iPhone SE, iPhone 14 and Pixel 7 sizes, at 320px wide and in landscape. Every field has a label, the page works by keyboard alone, status messages are announced to screen readers, and inputs use 16px text so iPhone doesn't zoom in. On phones, Download PDF opens the share sheet (Save to Files, Print, or another app) where the phone supports it, and downloads the file otherwise.

# Emergency wallet card maker

A one-page tool for making a printable, foldable emergency wallet card, like the household preparedness cards governments recommend for cyber attacks and long outages.

Open the site, pick your banks and card companies from the list, fill in your contacts, pharmacy, doctor and insurance, then download the PDF or print. You get one Letter-size sheet with two cards that fold accordion-style to credit-card size. Anything left blank prints as a line to fill in by pen.

- Nothing you type is saved or sent anywhere. It stays in your browser tab.
- Phone numbers format as you type (919-555-0123).
- Bank and card numbers are each company's main customer service line, checked in December 2026. The number on the back of your own card is always the one to trust.
- Leave off member IDs and account numbers. If the card is lost, they could be misused.

## Files

- `index.html`: the whole app
- `js/jspdf.umd.min.js` (jsPDF 2.5.1, MIT) and `js/html2canvas.min.js` (html2canvas 1.4.1, MIT): used only to build the PDF

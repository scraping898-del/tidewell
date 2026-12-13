# tidewell

Tidewell Studio is a two-person wedding and portrait studio in Duluth, and its whole website is the few static pages in `site/`. The gallery page is what couples look at on their phones, usually on slow lake-shore signal.

In October a single 4 MB photo went into the gallery and the page took eleven seconds to open on a phone. Three couples wrote to say it was broken and one asked for a refund of the deposit. From now on every pull request gets a page weight report as a comment, so the photographers see the cost of a photo before it goes live. The limits are in `budget.json`: no single image over 250 KB, and no more than 700 KB for the whole site. A pull request over either limit fails.

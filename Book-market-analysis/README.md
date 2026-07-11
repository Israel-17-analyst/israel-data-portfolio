**Book Market Analysis Dashboard

An end-to-end data pipeline project — from automated web scraping through data cleaning to Power BI visualisation — applied to books.toscrape.com, a sandbox site with 50 book categories.

What makes this project different from a typical scraping exercise is what was deliberately excluded. After discovering that prices and ratings on the source site are randomly assigned, all price and rating visuals were removed from the dashboard rather than presenting fabricated insights. Two additional data quality issues were identified and cleaned: 152 books miscategorised under a site fallback label ("Default") and 67 records where the scraper captured a UI element as a category name ("Add a comment"). The final clean dataset of 781 books across 48 genuine categories is what the dashboard is built on — not the raw 1,000 records the scraper first returned.

The analytical decision to exclude random data and document why is the core skill this project demonstrates. Anyone can scrape a website and build a dashboard. Not everyone checks whether the numbers they're charting are real.

Dataset
Source: books.toscrape.com (sandbox practice site)
Scraped: December 2025
Raw records: 1,000
Records removed: 219 (152 Default + 67 Add a comment — site artifacts)
Final clean dataset: 781 books across 48 categories

Key Findings
The top 5 categories — Nonfiction (110), Sequential Art (75), Fiction (65), Young Adult (54), Fantasy (48) — account for 352 books, representing 45.1% of the total catalogue
10 of 48 categories contain only a single book each, indicating a heavily concentrated platform with a significant long tail of niche genres
Nonfiction is the dominant category with 110 books — nearly 1.5x the second largest category
Sequential Art (comics, graphic novels, manga) is the second largest category at 75 books — ahead of Fiction and Young Adult, which is non-obvious without category-level analysis
No books are priced under £10 — the platform has no budget tier (note: prices are randomly assigned by the source site and carry no real market meaning)


What Was Excluded and Why
Average Price KPI — randomly assigned by source site, not real market data
Average Rating KPI — randomly assigned by source site, not real reader sentiment
Price vs Rating scatter plot — correlation between two random variables proves nothing
Average Price per Category — averages of random numbers grouped by category
Average Ratings per Category — same reason as above
Top 10 Most Expensive Books — "most expensive" is meaningless when prices are random

Pipeline
Stage 1 — Scraping
Built with Python (requests, BeautifulSoup, pandas). Key design decision: dynamic category URL discovery from the site sidebar rather than hardcoded URLs. The original version hardcoded URLs with incorrect sequential numbers (fantasy_1, romance_2) that did not match the site's actual structure — causing 48 of 50 categories to return 404 errors silently, producing only 2 categories instead of 50. The fix replaced all hardcoded URLs with sidebar-parsed discovery.

Stage 2 — Cleaning
Removed 152 Default records (site fallback label), 67 Add a comment records (UI element captured as category), and confirmed that prices and ratings are randomly assigned — excluding them from all downstream analysis.

Stage 3 — Visualisation
Built in Power BI Desktop. Dashboard includes 4 KPI cards (Total Books, Total Categories, Most Books Category, Least Books Category), a Category Concentration donut (top 5), Top 10 Categories bar chart, Price Distribution histogram (methodology demonstration only), and 2 slicers (Category, Price Bin).

Tools

Python (requests, BeautifulSoup, pandas) · Excel for cleaning and statistical analysis . Power BI Desktop (DAX, calculated columns, slicers)

Files in This Folder
book_scraper.py — full Python scraper with dynamic category discovery
Books_All_Categories.csv — raw scraped dataset (1,000 records, pre-cleaning)
book_market_analysis.pbix — Power BI dashboard file
Books_Business_Report.pdf — business-facing analysis report
Books_Technical_Writeup.pdf — technical pipeline writeup
screenshots/ — dashboard views for quick preview without opening Power BI


Limitations
219 records excluded (21.9% of raw scrape) due to site-level data quality issues and one scraper artifact
10 categories with only 1 book each are analytically limited at the category level
Prices and ratings are randomly assigned — any future version should enrich with real data (e.g. Goodreads API) to make these dimensions analytically valid
Dataset reflects a point-in-time scrape from December 2025**

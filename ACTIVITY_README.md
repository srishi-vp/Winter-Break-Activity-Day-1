# Winter Break Activity – Day 1

**Batch:** 2023 CSE-DA  
**Date:** 07 December 2026  
**Programming Language:** Python 3

This repository contains solutions for the two Day 1 winter break programming tasks.

## Question 1: Smart Parking Management System

File: `smart_parking.py`

- Maintains a parking capacity of 50 slots.
- Allocates an available slot when a vehicle enters.
- Releases the allocated slot when a vehicle exits.
- Displays available and occupied slot counts.
- Displays a message when parking is full.

**Concepts used:** Classes and objects, lists, dictionaries, loops, and conditional statements.

## Question 2: Trending Hashtag Detection

File: `trending_hashtags.py`

- Accepts social media posts with timestamps.
- Extracts hashtags from each post.
- Counts hashtag occurrences within a rolling 60-minute window.
- Removes posts outside the active window.
- Displays the top five trending hashtags after each new post.

**Concepts used:** Regular expressions, `Counter`, date/time handling, list filtering, and the sliding window technique.

## How to Run

Make sure Python 3 is installed. Open a terminal in this folder and run:

```bash
python smart_parking.py
```

To run the hashtag program:

```bash
python trending_hashtags.py
```

No third-party packages are required.

**Note:** For Question 2, enter posts in chronological timestamp order (oldest to newest), as expected in a live incoming-post stream.

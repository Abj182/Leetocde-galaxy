# LeetCode Galaxy

My solved LeetCode problems, drawn as an interactive spiral galaxy. Topics are star systems and each problem is a planet orbiting one of them.

**Live demo:** https://abj182.github.io/Leetcode-galaxy/

## Features

- Spiral galaxy with a glowing core, nebulae and twinkling stars
- Problems coloured by difficulty: Easy, Medium, Hard
- Drag to rotate, scroll or pinch to zoom
- Click a topic or problem to see its connections and open it on LeetCode
- Search by problem number or title
- Show or hide each difficulty
- Save the current view as a PNG

## Built with

HTML, CSS and JavaScript (Canvas 2D, no framework) for the page, and Python with `requests` to fetch the data.

## Use it with your own profile

1. Install the dependency:

   ```bash
   pip install requests
   ```

2. Run the script:

   ```bash
   python fetch_solved.py
   ```

3. Paste your `LEETCODE_SESSION` and `csrftoken` cookies when asked. Find them in your browser's developer tools under Application (Storage in Firefox), then Cookies, then `https://leetcode.com`.
4. Serve the folder, so the page can read `solved.json`:

   ```bash
   python -m http.server
   ```

5. Open http://localhost:8000. You can also open `index.html` directly and choose `solved.json` with the file button.

> **Keep your cookies private.** `LEETCODE_SESSION` gives access to your account. Never commit it or share it.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The galaxy visualisation |
| `fetch_solved.py` | Saves your solved problems to `solved.json` |
| `solved.json` | Your problem list (created by the script) |

## Note

The script uses LeetCode's unofficial GraphQL API, which may change. This project is not affiliated with LeetCode.

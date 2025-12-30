# GPX Trim by Distance

A lightweight command-line tool to **trim GPX files by distance**, allowing you to extract a segment of a route or activity between two kilometer markers.

This tool is useful for cyclists, runners, hikers, and route planners who want to:
- Create partial routes from long GPX files
- Analyze specific segments of an activity
- Share only a section of a route
- Prepare custom navigation files for Garmin, Wahoo, etc.

---

## ✨ Features

- Trim GPX tracks by **start and end distance (kilometers)**
- Works with standard GPX files (`.gpx`)
- Outputs a clean, valid GPX file
- Simple command-line interface (CLI)
- Cross-platform Python script
- Windows standalone executable available (no Python required)

---

## 📦 Installation

### Option 1: Python (Developers)

Requirements:
- Python 3.10+

Clone the repository and install dependencies:

```bash
git clone https://github.com/your-username/gpx-trim-by-distance.git
cd gpx-trim-by-distance
pip install -r requirements.txt 
```

Option 2: Windows Executable (End Users)

Download the prebuilt Windows executable from the Releases section.

No Python installation required

Windows 10 / 11 supported

🚀 Usage
Command-line usage

```bash
python trim_gpx.py input.gpx --start-km 5 --end-km 20
```
Or, on Windows:
```bash
gpx-trim.exe input.gpx --start-km 5 --end-km 20
```

Arguments
Argument	Description
input.gpx	Path to the input GPX file
--start-km	Starting distance in kilometers
--end-km	Ending distance in kilometers
--output	(Optional) Output file name

📤 Output

A new GPX file is created containing only the selected distance range

By default, the output file is saved in the same directory as the input file

🧠 How It Works (High-Level)

Parses the GPX track points

Calculates cumulative distance between points

Keeps only points between start-km and end-km

Writes a new GPX file with the trimmed track

This ensures distance accuracy while preserving elevation and timestamps when available.

🧪 Testing

Unit tests are included to validate:

Distance calculations

Trimming logic

Edge cases (out-of-range values)
```bash
pytest
```

🛠️ Development Notes

Built with simplicity and portability in mind

Designed to be packaged using PyInstaller

Windows executable includes version metadata

📄 License

This project is licensed under the MIT License.

You are free to:

Use the software

Modify it

Distribute it

Sell compiled versions

See the LICENSE file for details.

⚠️ Disclaimer

This software is provided "as is", without warranty of any kind.
Always verify trimmed routes before using them for navigation or safety-critical activities.

👤 Author

Abraham Cyrman Jimenez

⭐ Support the Project

If you find this tool useful:

Star the repository ⭐

Share it with fellow cyclists or runners

Consider purchasing the compiled version if available



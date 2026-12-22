# GPS Spoofing Detector for UAV Flight Logs (demo)

A Python tool that reads a flight log and flags physically impossible movements.

## Rules
- Impossible speed: above 50 m/s
- Sudden altitude change: above 20 m/s
- Data gap: longer than 3 seconds

## Usage
python detector.py

To check another log, change the file name in the open(...) line.

## Notes
- The flight data is simulated, not recorded from a real UAV.
- Slow, gradual spoofing may not be detected by these rules.
- Work in progress. Code and output are currently in Turkish.

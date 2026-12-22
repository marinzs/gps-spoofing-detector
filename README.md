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
- Known gap: speed is averaged over the time between two points. If data is
  lost for 60 s and the position jumps 2 km, the speed is only 33 m/s and stays
  under the 50 m/s limit. The tool reports the data gap but not the jump.
  Planned fix: mark the first position after a gap as "needs verification".

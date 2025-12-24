# Sudo Air: AQI analysis of Bay Area

# Description

Nodes collecting Air Quality Data. Has 2 units:
- 2.5 micron particles (PM2.5) are extremely fine airborne pollutants, smaller than a human hair, that pose significant health risks because they can deeply penetrate lungs and enter the bloodstream, causing respiratory issues, heart problems, and other serious conditions, originating from sources like vehicle exhaust, factories, and wood burning, and are often monitored for air quality alerts.
- 10 micron (µm) particles, known as PM10, are a significant air pollutant: coarse dust, pollen, and mold that are inhalable (under 10 µm) but typically get trapped in the nose/throat, causing irritation, though larger ones (2.5-10 µm) can enter the lungs, affecting those with heart/lung conditions; they're a mix from industry, vehicles, dust, etc., and while less harmful than smaller PM2.5, they still pose health risks, with good masks helping filter them.

Also has data:
- location (closest tower)
- voltage (battery life?)
- capture time

Data goes to notehub:

I have node10
Node10: dev:869965060869009

all of the nodes publish their data here
- https://notehub.io/project/app:b524d40a-52fc-4acd-a198-571298759ff3/devices

to see my specific node data go to events and filter

# Information on AQI levels
https://atmotube.com/blog/particulate-matter-pm-levels-and-aqi

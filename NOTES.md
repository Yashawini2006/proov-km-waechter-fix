# What I checked, and what the agent got wrong

## What the agent got wrong

The original wear calculation used floor division, so a car at 14,900 km out of a 15,000 km service interval was calculated as 0% worn instead of about 99.3%. I also found that a missing `last_service_km` reading was being treated as 0, which could incorrectly make a car appear fully worn. The fleet report also crashed when that reading was missing. Finally, I found that `MILES_PER_KM` was set to 1.609 even though the conversion from kilometres to miles should use approximately 0.621371.

## What I checked before I accepted its work

I ran the pytest test suite before and after making the fixes. Initially, the three existing tests failed. After fixing the wear calculation and missing-reading handling, all tests passed. I added a test to make sure the fleet report does not crash when `last_service_km` is missing. I also ran `python verify.py`, which confirmed that the 15,000 km service interval and 80% warning threshold were unchanged and that the wear calculation, report, average wear, and km-to-miles conversion were correct.

## What the data actually said

The breakdown history showed that `km_since_service` was the strongest separating factor, followed by `avg_daily_km` and `load_factor`. Total mileage (`odometer_km`) looked like an obvious factor, but the averages for cars that broke down and cars that did not were almost identical, so it did not meaningfully separate the groups. Age (`age_years`) also showed almost no difference between the two groups.
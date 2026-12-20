# P10 engineering review

## Design

Draw or describe your data flow. Which responsibilities can change independently? Which abstraction did you omit?

## Evidence

Record the command and test summary. Show one bug your tests caught and the assertion that detected it. Include a sanitized log sample.

| Limit | Three elapsed times (s) | Median (s) | Peak calls | Outcome totals | Matches expected? |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 4 | | | | | |

Describe the profile or memory measurement. Include dataset size, Python version and the limitations of your measurement.

## Interview discussion

1. Why does the corrected INC004 get processed while the second INC001 is skipped?
2. What prevents a temporary outage from causing unlimited retries? How would you handle a non-idempotent action?
3. How do you preserve output order when requests finish in a different order?
4. Where does cancellation release resources? What if a background thread is already running?
5. What happens on two simultaneous cache misses? What happens after a catalogue update?
6. How would you enforce a provider quota across four application processes?
7. Which structures still grow with input size? How would you adapt the design to one million tickets?
8. How would you add a provider and test it without using paid services?

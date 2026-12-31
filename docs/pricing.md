# Kling 4.5 API pricing

loopling sells the Kling 4.5 API pay as you go, with no subscription: <!-- prices:start line model=kling-4.5 -->$0.0295 a second at 480p and $0.1398 at 1080p<!-- prices:end -->, sound included.

## A clip

<!-- prices:start ladder model=kling-4.5 seconds=3,5,8,10,15,30,45 -->
| Clip | 480p | 1080p |
| --- | ---: | ---: |
| 3 s | $0.09 | $0.42 |
| 5 s | $0.15 | $0.70 |
| 8 s | $0.24 | $1.12 |
| 10 s | $0.30 | $1.40 |
| 15 s | $0.45 | $2.10 |
| 30 s | $0.89 | $4.20 |
| 45 s | $1.33 | $6.30 |

Kling 4.5, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026.
<!-- prices:end -->

A prompt alone, a first frame, or a first and a last frame: the same price. A failed clip costs nothing.

## Beside the official price

<!-- prices:start official models=kling-4.5 -->
| Model | Resolution | Official price | loopling | Below official |
| --- | --- | ---: | ---: | ---: |
| Kling 4.5 | 480p | $0.0660 | $0.0295 | 55% |
| Kling 4.5 | 1080p | $0.2460 | $0.1398 | 43% |

US dollars per second of video, audio included. Ours from [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026; the official prices from the makers' own pages, read December 27, 2026.
<!-- prices:end -->

The official price is Kling's own API price, on [Kling's pricing page](https://kling.ai/dev/pricing).

## What a budget buys

<!-- prices:start money models=kling-4.5,kling-4.0 usd=100 -->
| Model | 480p | 720p | 1080p |
| --- | ---: | ---: | ---: |
| Kling 4.5 | 3,389 s | – | 715 s |
| Kling 4.0 | – | 1,104 s | 738 s |

Whole seconds of video $100 buys. From [`/v1/models`](https://loopling.ai/v1/models), read on December 31, 2026.
<!-- prices:end -->

## Read the price in code

```python
import math

import requests

model = requests.get("https://loopling.ai/v1/models/kling-4.5").json()
for resolution, rate in model["pricing"]["usd_payg_per_second"].items():
    clip = math.ceil(round(rate * 45 * 100, 6)) / 100  # rounded up to the cent, once a clip
    print(resolution, f"${rate} a second", f"${clip:.2f} for 45 seconds")
```

No key needed.

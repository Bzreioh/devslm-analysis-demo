# devslm-analysis-demo

Small Python module for testing the DevSLM **Code Analysis** page
(AI review + static analysis).

`messy.py` intentionally contains:

- unused imports (`json`, `os`, `sys`) — ruff `F401`
- an unused local (`y`) in `unused_helper`
- a logic bug: `total_with_discount` **adds** the discount instead of
  subtracting it (AI review should catch this)
- a mutable-default-argument bug in `add_to_cart`

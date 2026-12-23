# Check Slow Pages

When customers sign in and see a spinner, find out what keeps them waiting for the first thing they need.

A sample store asks its database 41 questions to show 40 orders. Asking for the items together takes just two questions and gives the same list. Yet customers could still wait if the page hides their orders until a promotional banner arrives. This check helps you tell those problems apart.

## Try it on your app

Give your AI coding assistant [the instructions](SKILL.md) and access to a safe test version or a summary of your timings. Leave out customer data, passwords and private logs. Paste this request.

> Customers sign in and wait to see their orders. What has to finish first? Show me what the page waits for, what the server repeats and the smallest test that would confirm the cause. Separate measured results from guesses. Review only.

Ask for a short [report](report.md). Your assistant checks what happens behind the scenes. You can check the result without reading code. Using the same device, connection and test account, repeat the same sign-in several times before and after a proposed change. Time how long it takes to open the first order. Check the same items appear in the same order, including orders with no items. Record a first visit separately from a return visit. Fewer database requests alone cannot tell you how much sooner a customer can use the page.

## Try it without an app

Ask an assistant with Python 3.8 or newer and SQLite support to run `python3 scripts/demo.py` from this folder. No sign-in, downloads or database setup needed. It uses fictional orders in memory.

- At 10 and 40 orders, expect a deliberate FAIL before grouping the reads. The store asks more than two questions. After grouping, expect PASS and the same data. Zero and one order should pass both ways.
- The last two lines replay a made-up timeline. Orders arrive at 300 milliseconds and a banner at 900. Waiting for both keeps the orders hidden until 900. Showing them as soon as they arrive makes them available at 300 in this model. These numbers illustrate a decision the page makes. They are independent of the database test.

## Verification

A fresh agent found this skill from the VibeCoding guide using a question about a spinner after sign-in. On a separate development branch on macOS with Python 3.15.2 and SQLite 3.53.4, the agent ran the command above. The 10-order case went from 11 reads to 2 and the 40-order case from 41 to 2. Both went from FAIL to PASS. Zero and one order passed both ways. Separate checks confirmed the example catches reversed items, orders from another shop and a return to one extra read per order.

The repeated reads first surfaced in a different application. A comparison using simulated database responses there and the independent SQLite store example both showed the same pattern. Only the store example ran real database queries in this check. Browser timings, physical devices and other database engines remain unverified.

To repeat the extra checks, use a disposable copy of the demo. Make one change at a time and start from the original each time. Reverse the item order with `ORDER BY parent, pos DESC`, include both shops with `WHERE shop>0`, or disable grouping by replacing `if batch and rows:` with `if False:`. Run the same command after each change. Each altered copy should exit with an error.

With other tools, keep the same comparison. Increase the list size, count reads, check the same records appear in the same order and time the first useful action separately. Use your own database tools to count reads. The two-read limit belongs to this example.

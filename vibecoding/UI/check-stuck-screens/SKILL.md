---
name: check-stuck-screens
description: Find screens people cannot leave. Use for a missing back button, a dead end, a pop-up that will not close, a "Try again" that does nothing, an orphaned page, or a form step with no cancel. Reports what is stuck and the smallest fix. Read-only.
---

# Check Stuck Screens

Status: untested by an independent agent.

For every state a customer can see, answer two questions. How do they leave, and where do they land?

Use after adding pages, pop-ups or multi-step forms, or when someone reports being stuck. Skip it for slow pages, broken sign-in or wrong data, which need their own investigation.

## Steps

1. **List every state.** Start from the app's own routes and screen code. Count loading, empty, failed, offline and finished as separate states, because the normal version of a page often hides the problem. Add each pop-up, each form step, and each link or redirect that leads in. Note which screens lack the app's usual menu.
2. **Check the exit in each state.**
   - A visible control leads somewhere useful, including while loading and after a failure. A menu is a fallback. It does not replace a way back to the previous screen.
   - The destination does not send the person straight back.
   - Pop-ups have a visible close control on a phone.
   - Form steps have Back or Cancel, and an edit can be abandoned without saving.
   - A control disabled during a save works again if the save fails.
3. **Test "Try again".** Follow it to the request it should repeat. In a test environment, make the request fail, press the button and count requests. No new request means the button does nothing.
4. **Try the browser or phone Back button** with a pop-up open and halfway through a form. Record what happens and any typed text that is lost.
5. **Confirm in the running app** with test accounts, on phone and desktop sizes. If you only read code, say so.

## Report

Put the worst first. Give the screen, how someone gets there, what happens, where the code is and the smallest fix.

- **Dead end.** Nothing on the screen works.
- **Trapped.** The only way out is forward or by saving.
- **Missing way back.** The menu works, but there is no link to the previous screen or no close control.
- **Confusing.** The exit works but leads somewhere unexpected.

List the screens that passed and anything left unchecked.

## Dead ends

- Searching the code for "back" finds the buttons that exist, not the ones that are missing. Open each screen and read what it displays in every state.
- Seeing "Try again" on the screen proves nothing. A page refresh can leave the failed request unrepeated.
- Escape and tapping outside a pop-up are easy to miss on a phone. Do not count them as the visible exit.

## Proof

Show the stuck state before the fix and the working exit after it. Add a test that opens that state and uses the exit.

## Stop and ask

Get the owner's approval before changing the app or testing in production. Some one-way steps protect people, such as age checks, consent, safety messages and payments. Report them, and never suggest a route around the protection. Use made-up accounts and keep customer details out of the report.

# Discover New Skills

After a tricky feature build, find out what to teach your AI assistant so you can skip the same dead ends next time.

Imagine your store imports a $24 bag at $6. You fix the price. Then a supplier moves a column and it happens again. Should you teach your assistant a whole new process? In this case, a small automatic check can catch the problem whenever a file arrives. Save the skill for work that takes judgment.

## Try it with your project

Give your assistant [SKILL.md](SKILL.md) and the notes from one finished feature, or point it to the relevant changes in your project. Remove customer details, credentials and private logs first. Paste this request.

> Use Discover New Skills on the feature we just finished. What cost us extra attempts? What should our assistant learn, what could a simple check catch, and what could another founder actually use? Show me the evidence and any missing tests. Just give me the review.

Ask yourself whether you can point to the original mistake, the step you could skip next time and the result that shows the better approach worked. If the answer recommends sharing something, check what another founder could do with different tools.

## Try it without a project

Attach [the fictional build notes](examples/build-notes.md) and the skill to your assistant. Ask for a separate review of each feature. No accounts, code or installation needed.

- **Booking confirmations.** A useful answer preserves the team's way to trace duplicate emails and flags the risk to cancellations. The notes give no proof that another booking service works the same way.
- **Download links.** A useful answer explains why receiving an email alone proves too little. It follows the link as the intended recipient, checks that others stay blocked and shows which steps carried over to invitations. The fictional tests establish no live result.

For the price example, an assistant with Python 3 can run `python3 scripts/demo.py` from this folder. Look for one deliberate failure when the columns move, then a pass when the importer reads the column name. The review should recommend a repeatable check.

## Boundaries

The assistant reviews what you provide. You decide which lessons deserve a separate project. The review does not install skills, change your product or publish anything. Fictional examples illustrate the decisions. They cannot certify a fix for your store.

## How we checked this skill

One fresh agent found the skill from the folder guide and separated the three example outcomes into an automatic check, a team workflow and a possible shared skill. A second agent reviewed real changes to a mobile chat screen using Git history. It held back a wider recommendation because the changes alone could not establish results on a physical phone. These runs checked the review process. They did not test a phone or a live checkout.

A fresh agent found this skill from the VibeCoding guide and ran `python3 scripts/demo.py` from this folder on macOS 12.7.6 (Intel), Python 3.15.2, at commit `261292c`. Both methods read the original $24 price correctly. After the supplier moved the price column, reading column two returned $6 (the expected failure). Looking up the column named `price` still returned $24. The script exited with code 0 because it reproduced both the mistake and the correction. This checks the fictional catalog example only.

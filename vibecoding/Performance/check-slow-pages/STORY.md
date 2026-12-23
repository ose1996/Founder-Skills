# LinkedIn draft

When I wanted to know why a page took so long to open after sign-in, I started with what I could see. What was the screen waiting for?

A collaborator spotted something behind the screen. The app asked for a list, then went back to the database for the details of each entry.

We tried the same pattern in a tiny fictional store. With 40 orders, it took 41 database reads to get the orders and their items. Asking for all the items together took two. We checked the contents and order of the results, including an order with nothing in it.

I still couldn't say how much sooner a customer would see the page. The screen could be waiting for something else too.

That's why I called this check **Check Slow Pages**.

Try asking your AI assistant, “When my customer opens this page, what has to finish before they can do the first thing they came for? Show me how you know.”

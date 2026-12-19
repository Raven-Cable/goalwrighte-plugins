# Goalwrighte

Check what you just built in a real browser. Describe a user journey in plain language or
Gherkin, and Goalwrighte's agent walks it on your deployed Site and reports what it saw, step by
step. You decide whether it passed.

## What's included

- **The Goalwrighte MCP server**, `https://app.goalwrighte.com/mcp`. Your agent uses it to list and
  add Sites, write Goals, start Runs, and read their results and screenshots.
- **The `goalwrighte` skill**, which tells the agent when to run a Goal and how to report it.

The plugin runs nothing on your computer.

## Set up

Add the plugin, then sign in when your agent asks. A browser opens Goalwrighte, where you sign
in and choose the Workspace the agent acts in. The steps for each agent are in
[the setup guide](https://github.com/Nemesisesq/goalwrighte-plugins#readme).

Runs need an app at a public URL. A new Site gets 3 read-only Runs. Prove that you control the Site,
with a DNS record or a file it serves, to run Goals that send forms or sign in.

## Try it

- "Try Goalwrighte's sample Site and show me what the Run saw."
- "Check the sign-up flow on my Site with Goalwrighte."
- "Why did my last Goalwrighte Run fail?"

## What it sends

Your agent sends the Goalwrighte server the Site addresses, Goals and judgments it passes to the
tools. Goalwrighte then opens your Site in its own browser. The plugin contacts no other service.
Site passwords are stored only on the Goalwrighte dashboard and never pass through your agent.

[Privacy Policy](https://app.goalwrighte.com/privacy) ·
[Terms](https://app.goalwrighte.com/terms) ·
[Security](https://app.goalwrighte.com/security) ·
[support@goalwrighte.com](mailto:support@goalwrighte.com)

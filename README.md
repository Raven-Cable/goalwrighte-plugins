# Goalwrighte plugins

Connect Claude Code, Codex or Antigravity to [Goalwrighte](https://app.goalwrighte.com): QA for teams that
don't have QA. Describe a user journey in plain language, and Goalwrighte's agent walks it in a
real browser on your Site and reports what it saw.

Each plugin adds the Goalwrighte MCP server (`https://app.goalwrighte.com/mcp`) and a skill
that tells the agent when and how to run Goals.

## Claude Code

```
/plugin marketplace add Raven-Cable/goalwrighte-plugins
/plugin install goalwrighte@goalwrighte
```

Then run `/mcp`, choose `goalwrighte`, and Authenticate. Your browser opens Goalwrighte; sign in
and pick the Workspace the agent acts in.

## Codex

```
codex plugin marketplace add Raven-Cable/goalwrighte-plugins
codex plugin add goalwrighte@goalwrighte
codex mcp login goalwrighte
```

Select your Workspace in the browser.

For either agent, if your account is waiting for approval, reconnect once approved. The plugin connects to Goalwrighte over MCP.
You do not need to install anything in WordPress.

## Antigravity

```
agy plugin install https://github.com/Raven-Cable/goalwrighte-plugins/tree/main/plugins/goalwrighte
```

Your browser opens Goalwrighte to sign in when the plugin first connects.

## Try it

Ask your agent: "Check the sign-up flow on my Site with Goalwrighte." No Site yet? Ask it to try
Goalwrighte's sample Site.

## Check a WordPress theme on staging

After [Claude Code](#claude-code) or [Codex](#codex) setup, replace the example URL
and menu label with yours. Use an HTTPS staging copy you control, with test content.
Goalwrighte Cloud needs to reach the site. If you use LocalWP or DDEV on your own computer,
copy the site to hosted staging first. Cloud cannot reach your localhost.

Try this prompt for a visitor check.

> Use Goalwrighte on https://staging.example.com only. From the home page, follow
> Contact in the main menu. Check that Name, Email, Message and the Send button
> are visible together. Do not enter data or send the form. Return the Run link,
> what the browser saw and the first failed or unclear step.

Choose the right Workspace and confirm the Site origin. If the Site is missing,
a Workspace Owner can add it. A Run uses Workspace allowance. Review the evidence
before marking anything verified. Finding a form does not establish delivery.

### Check a page behind WordPress sign-in

1. Have the Owner complete Origin proof for that staging hostname using the DNS
   record or file Goalwrighte supplies. A hosting provider’s private access screen
   is separate from WordPress sign-in. Keep it in place and use a reachable test
   environment.
2. Use a dedicated **Subscriber** on staging for a profile check. In the Goalwrighte
   dashboard, configure the Site’s sign-in URL (often `/wp-login.php`), the actual
   field and button labels, and the same-origin success URL. Store the Site credential
   there only. Keep passwords out of chat, Goals and scripts.
3. Try this prompt, adjusting the profile page for your theme.

> On my verified staging Site only, use Goalwrighte to check the signed-in
> subscriber profile. Confirm the Site sign-in is configured and use a Goal marked
> as requiring sign-in. Open Profile and check that Display name is visible.
> Do not change or save anything. Stop if sign-in is unavailable. Show the Run link
> and evidence, without copying personal details.

Prefer a terminal? See the [Goalwrighte CLI](https://github.com/Raven-Cable/goalwrighte-cli).

## Headless and CI

Skip the plugin and pass a Full access Workspace API token from the Workspace page:

```
claude mcp add --transport http goalwrighte https://app.goalwrighte.com/mcp \
  --header "Authorization: Bearer gwc_..."
```

## License

[MIT](LICENSE)

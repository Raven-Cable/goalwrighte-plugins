---
name: goalwrighte
description: Check a WordPress site or another web feature in a real browser with Goalwrighte. Use after building or changing something a user sees on a deployed web app, when the user asks to QA, UAT, test or check a user journey (sign up, checkout, a form), or to check a bug report.
---

# Goalwrighte

Goalwrighte runs Goals, plain-language browser checks, against a Site: an agent walks the
journey in a real browser and reports what it saw. The `goalwrighte` MCP server has the tools.

## First use

If a tool answers 401, the person hasn't signed in yet. Ask them to authenticate the
`goalwrighte` server in their agent's list of MCP servers. A browser opens, where they sign in
or create an account and choose a Workspace. The steps for each agent are in
[the setup guide](https://github.com/Raven-Cable/goalwrighte-plugins#readme).

## WordPress staging

- Confirm the Workspace and exact, reachable staging origin with `list_sites`. If account
  approval is pending, stop until approved and reconnect. For LocalWP, DDEV or localhost
  visible only on the developer’s machine, ask for a hosted staging copy. Leave access
  controls in place. Never switch to production to make a check work.
- For a visitor, try a read-only Goal that follows Contact from the home page and
  checks the visible form labels and Send button without filling or submitting anything.
  Adapt labels to the site. Do not claim delivery from a visible form.
- For a signed-in profile check, confirm Origin proof and use `read_sign_in_config`
  and `site_credential_status`. If setup is missing, direct the Owner to configure
  WordPress sign-in and store a dedicated staging Subscriber credential on the dashboard.
  Never ask for a password. Use `read_goal` to confirm the chosen Goal requires sign-in.
  For a new dedicated Goal, use `set_goal_sign_in` with `needs_sign_in` true before
  `start_run`. Leave shared visitor Goals unchanged.
- Check for a visible profile field without saving changes. Never publish, purchase
  or submit an enquiry as part of these examples. Report the Run link and the first
  failed or uncertain step from `read_run_evidence`, omitting personal data.

## Check a feature

1. `list_sites` and pick the Site for the app. Runs need a public origin.
   - No Site yet: `add_site` with the origin (Owner only). Until its Origin proof is verified,
     the Site gets 3 read-only Runs: public pages only, no forms sent, no sign-in.
   - For full Runs, with forms and sign-in, publish the Site's token as the TXT record or the
     well-known file it names, then `check_origin_proof`.
   - The app only runs on localhost: it needs a public URL first (a deploy, preview URL or
     tunnel). Say so instead of guessing.
   - Just trying Goalwrighte: `try_sample_site` adds a ready sample Site with one Goal.
2. `list_goals` to reuse a Goal that fits. Otherwise write one with `write_goal`, as one
   Gherkin scenario that names what the user should see:

   ```gherkin
   Scenario: A shopper checks out
     Given I am on the home page
     When I add the first product to the cart and go to checkout
     Then I see "Order summary" with that product
   ```

   Judge what is visible on the page, not code or styling. One journey per Goal.
3. `start_run` with the Goal ids. Then `read_run` until its state is finished. Runs take
   about a minute; don't call it in a tight loop.
4. On a failure, `read_run_evidence` shows each step and the page. Fix the code if the app is
   wrong, or the Goal with `save_goal_version` if the Goal was wrong, then `rerun`.

## Results are not Verifications

A Goal's Result is the engine's output, and its Assessment is an automatic opinion. Neither is
a pass the person has accepted. Report what the Run saw and give the Run's `url`. Call
`record_verification` only with judgments the person has made themselves, never your own.

# Automatio

Gives the bots you build in LangBot the live web through [Automatio](https://automatio.ai).

| Tool | What it does |
| --- | --- |
| `automatio_search_web` | Finds pages: title, address, date and a short preview |
| `automatio_read_web_page` | The main text of one page |
| `automatio_take_screenshot` | A picture of a page, as a link that works for a limited time |
| `automatio_run_task` | A separate Automatio agent searches and reads the web on its own and writes the answer |
| `automatio_get_task` | The state and the result of an earlier task |

## Set up

1. Install the plugin.
2. Create an API key at [automatio.ai/integrations](https://automatio.ai/integrations?tab=api-keys). For tasks, switch on agent runs for the key.
3. Open the plugin's settings in LangBot and paste the key.
4. Use a model that can call tools.

Then ask your bot, for example:

> Search the web for the opening hours of the Louvre and tell me which day it is closed.

> Run a task: compare the free plans of three transcription services and write a short list with a source for each.

## Good to know

- LangBot ends a tool call after 180 seconds. `automatio_run_task` waits 150 seconds; after that it returns the task ID, the task keeps running, and `automatio_get_task` reads it later.
- `Country of the search` and `Language of the search` are two-letter codes for local results. `Characters of a page` limits the text of a page that goes to the model.
- Calls use credits of the Automatio account that the key belongs to. See [prices](https://automatio.ai/pricing).

The search words, page addresses and task texts go to automatio.ai. The plugin asks LangBot for no permissions and stores nothing.

Made by the company behind Automatio. MIT licence. Source: [automatio-co/langbot-plugin-automatio](https://github.com/automatio-co/langbot-plugin-automatio).

# Design Bytes Theme

The custom [Ghost](https://ghost.org) theme for [Design Bytes](https://design-bytes.com), a site about the threads of creativity in digital product design. It's built on a fork of [TryGhost/Starter](https://github.com/TryGhost/Starter).

## Features

- **Light and dark modes.** The theme follows the reader's system setting, and a header toggle lets them choose. Their choice is remembered.
- **Typography:** IBM Plex Serif headings and Inter body copy on a fluid 16px type scale. Ghost's font service provides the upright styles; the theme bundles true italics (`assets/fonts/`, SIL Open Font License).
- **Plain modern CSS:** cascade layers, design tokens, native nesting and container queries, with no framework. See [design-bytes-css-architecture.md](design-bytes-css-architecture.md).
- **Ghost admin settings respected:** the accent colour and fonts set in admin flow through the theme's tokens.
- **Theme settings** for the footer's publisher line and disclaimer.

## Browser support

Modern browsers from roughly the last two years: Safari 17.5+, and Chrome, Edge and Firefox from 2024 on. The CSS ships untranspiled, with no fallbacks. The newest feature it depends on is `light-dark()` for the light and dark colours. Older browsers will show broken colours.

## Accessibility

Colour tokens meet WCAG AA contrast in both modes (body text about 18:1, the weakest text pairing about 7:1). The theme includes a skip link, a keyboard-operable menu button that announces its state, a focus ring from the accent colour, and reduced-motion support.

## Ghost admin setup

These settings live in Ghost admin, not in the theme:

| Where | Setting |
|---|---|
| Settings → Design → Brand → Typography | Heading font **IBM Plex Serif**, body font **Inter** |
| Settings → Design → Brand | Accent colour (Design Bytes uses `#342828`; the theme lightens it automatically in dark mode) |
| Settings → General | Publication icon: shown in the header beside the site title |
| Settings → Design → Theme | Dark mode icon (optional reversed-out publication icon), publisher name, publisher URL, footer disclaimer, AI disclosure text, contact form endpoint (Formspree; defaults to the Design Bytes form) |
| Settings → Navigation | Primary menu (header) and secondary menu (footer, links only) |
| Pages | A page with the slug `contact` uses `page-contact.hbs`: its content, then the contact form |
| Post settings → Tags | Add the internal tag `#ai-assisted` to show the **AI disclosure** theme setting under the share links at the end of the post |
| Editor → Signup card | Place a sign-up anywhere in a post or page. The theme styles it to match the end-of-post panel and hides that panel on the same page. The editor's heading, subheading, button and disclaimer text are used; its background and layout options are not |

## Development

Requires Node.js and pnpm (the version is pinned in `package.json`).

```bash
pnpm install --frozen-lockfile
pnpm dev        # build CSS and JS, then rebuild and live-reload on save
pnpm build      # one-off production build into assets/built/
pnpm zip        # build and package the theme as design-bytes-theme.zip
pnpm test:ci    # zip and validate with gscan (fails on fatal issues)
npx gscan .     # full validation report, including errors and warnings
```

### Local Ghost

The theme is symlinked into a local Ghost install, so Ghost always serves the files on disk:

```bash
ln -s ~/design-bytes-theme ~/db-ghost-local/content/themes/design-bytes-theme
```

Activate it under Settings → Design → Change theme. CSS and template edits show on refresh while `pnpm dev` runs. New partials or `package.json` changes need `ghost restart`.

## Project structure

```
assets/css/
  index.css           entry file: layer order and imports
  reset.css           layer: reset
  tokens/             layer: tokens (primitives and semantic tokens)
  base.css            layer: base (bare HTML elements)
  layout.css          layer: layout (content grid, feed, flow)
  components/         layer: components (header, card, buttons, …)
  ghost/              layer: ghost (post content, Koenig cards, Portal)
  utilities.css       layer: utilities (.responsive-image, .visually-hidden, …)
assets/js/            theme toggle, mobile menu, infinite scroll
partials/             site header, site footer, card, theme toggle, icons
*.hbs                 page templates
```

**Home page sign-up.** On page 1 of the home page, the standard sign-up panel sits as a full-width band after the lead post. It's hidden for signed-in members.

## Sections: Articles, Bytes and Resources

`/articles/` and `/bytes/` list every post tagged **Article** or **Byte**, using `articles.hbs` and `bytes.hbs`. They're defined in [routes.yaml](routes.yaml), and [redirects.yaml](redirects.yaml) sends the old `/recent-bytes/` page to `/bytes/`. Neither file is part of the theme zip. Upload both in Ghost admin under **Settings → Labs** (Routes and Redirects). Each section's intro text is its tag's description in Ghost admin.

**Series.** `/series/` lists the three series, and each has a hub at `/series/<slug>/`: AI and Design Systems (`ai-and-design-systems`), Craft and AI (`craft-and-ai`) and Craftsmanship (`craftsmanship`). A series is a public tag in Ghost admin, and its description is the hub's intro. Posts with a series tag get a "Part of a series" note, and the craft series get their own sign-up wording. The AI and Design Systems wording offers the readiness checklist, so it waits for the **Checklist signup** theme setting. To add a series, add its tag to `routes.yaml`, `partials/series-note.hbs` and `series-index.hbs`.

`/resources/` lists every post tagged **Resource**, using `resources.hbs`. It's a collection rather than a channel, so Resources stay out of the home feed and the untyped "Read next" list. Each type tag (Article, Byte, Resource) also gives its posts a pill linking to the section, and a "More …" list at the end of the post.

To give `/resources/` a hero, switch on **Feature this post** for a Resource in Ghost admin. The newest featured Resource shows large above the grid on page 1, and the grid below it shows the rest two across at the same size. With no featured Resource, the page is the plain grid.

## Robots and AI use

[robots.txt](robots.txt) in the theme replaces Ghost's default. It keeps Ghost's rules and adds [Content Signals](https://contentsignals.org): `search=yes, ai-input=yes, ai-train=no`. Search engines and AI answer tools (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, Perplexity) may read and cite pages. AI training crawlers (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot and others) are disallowed. Ghost still generates `llms.txt`, `llms-full.txt` and a `.md` version of each post.

## Deployment

Merging to `main` runs the **Deploy Theme** workflow. It runs the theme checks, then deploys the theme to Ghost Pro using the repository secrets `GHOST_ADMIN_API_URL` and `GHOST_ADMIN_API_KEY`, so a merge to `main` goes live. Routes, redirects and admin settings aren't deployed; change those in Ghost admin. Repository activity (pushes, pull requests, deploys) is recorded in the Design Bytes Custom Theme project in Basecamp by the **Basecamp Activity** workflow: as cards in the Done column of the Card Table once the `BASECAMP_CLIENT_ID`, `BASECAMP_CLIENT_SECRET` and `BASECAMP_REFRESH_TOKEN` secrets are set (run `python3 .github/scripts/basecamp-oauth.py` once to set them), otherwise as lines in the project Chat.

## License

Released under the [MIT license](LICENSE). Based on Ghost Starter, copyright (c) 2013-2026 Ghost Foundation.

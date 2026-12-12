<!-- LOVABLE:BEGIN -->
> [!IMPORTANT]
> This project is connected to [Lovable](https://lovable.dev). Avoid rewriting
> published git history — force pushing, or rebasing/amending/squashing commits
> that are already pushed — as it rewrites history on Lovable's side and the
> user will likely lose their project history.
>
> Commits you push to the connected branch sync back to Lovable and show up in
> the editor, so keep the branch in a working state.

## What Lovable manages

Rules outside this block are the project's own. Change the pieces below in
Lovable, not by hand. With the [Lovable MCP](https://mcp.lovable.dev)
connected, `send_message` asks Lovable to do it; otherwise ask the user to
use the editor.

- **Database.** Do not add or edit `supabase/migrations/` or `drizzle/`.
  Ask Lovable to change the schema.
- **Generated files.** Do not edit a file whose header says it is automatically
  generated.
- **AI gateway.** Keep model calls on Lovable's gateway, and keep
  `LOVABLE_API_KEY` out of browser code.
- **Connectors.** Lovable provides native connectors. `list_connectors` shows
  which are enabled; `add_connector` only returns the dashboard link. When a
  connector is enabled, calls go through the connector gateway and need
  `LOVABLE_API_KEY`. When Lovable does not provide one, users can bring their
  own key and store it in Secrets.
- **Secrets.** Lovable manages them. Do not put secret values in the repo.
<!-- LOVABLE:END -->

## Site structure (UPVISION)
- No visitor chatbot or chat handlers; keep the pricing archive and private chat_leads records.
- Repeating sections live once in src/components/site/ (PageHero, Section, SectionHeader, blocks.tsx, forms.tsx) and pages compose them: design changes must apply site-wide.
- DisplayTitle is static by default; only the homepage opts into useHeroTyping. Animated headings clip measured full text nodes instead of splitting strings so translations, wrapping and layout remain intact; run once on entry, replay for changed copy, and skip motion for reduced-motion users. Shared subpage hero title containers have no entrance animation.
- SolutionPage joins ordinary title fragments into one text segment before rendering PageHero, so headings use available width and typesetting can bind words across former forced breaks.
- Render statistics through AnimatedNumber, which reads the current router pathname and enables useCountUp only at /; subpages render final values immediately. Keep the final-value sizing layer and horizontal/vertical visibility checks so homepage gallery values wait for entry without layout shifts.
- LeadForm shares a required, initially unchecked privacy consent across every variant and resets it after submission, so embedded and dedicated contact forms enforce the same consent flow.
- Forms post to /api/public/forms (VITE_FORMS_ENDPOINT overrides it for external hosting); lib/form-schema.ts is the contract. Edge Functions cannot be created here.
- Site copy lives in src/content/*.ts; wireframe images are Lovable asset pointers in src/assets/wf, resolved via src/lib/media.ts.
- UpvisionWordmark reuses the existing logo's letter paths with currentColor and no background, allowing a frame-free logo to follow section tokens.
- Section tones use the `.dark` class on the section to flip semantic tokens, so components never hard-code colours; the shared `soft` tone sits one step lighter than `dark` so two dark sections never meet with an identical background, and the shared `surface` tone is a near-white grey for light sections that need to read as their own surface, matching the page background behind the Solutions selector so those sections never look darker than it.
- Service/solution/reference/article pages without a dedicated file fall back to the shared $slug routes; sub-services without a page are id=slug sections of their area page, linked via serviceLink().
- Case studies use the original upvision.sk slugs under /referencia/$slug; each story is its own JSON in src/content/reference-stories, loaded on demand by loadReferenceStory, so list pages ship only catalog metadata. Story images are asset file names resolved by refMedia from src/assets/refs.
- The reference catalog keeps filter and page in URL search params, pages through paginate(), and derives its priority from homeReferences via reference-catalog.ts so curated ordering stays synchronized without dropping other cases.
- Corners are sharp site-wide via zeroed radius tokens; in raw CSS/keyframes use var(--primary) etc., not var(--color-*) (those are inlined by @theme inline and don't exist at runtime).
- Shared goal selectors use design-system tabs with explicit activation, not mouse-enter selection, to avoid accidental changes and preserve keyboard access.
- Section titles and category labels use shared SectionHeading and Eyebrow components with global typography rules, so refinements stay consistent across pages without altering supporting copy.
- CTA links and form submissions share the `btn.base` sizing in site/ui.tsx; reserve `btn.lg` for hero actions so button dimensions remain consistent without changing navigation rows or quiet inline links.
- Grouped service overviews use ServicesEcosystem on the homepage and subpages so tile, grouping, and tone refinements propagate without duplicated layouts.
- Service mega-menu ordering stays presentation-local, with longer labels last; item icons are keyed by service slug, not area. Both mega-menus use one fixed-height, vertically centered tile class and shared MenuCardContents with quiet icons and cardArrow hover/focus reveals, so wrapping and interaction remain consistent. Solution menu descriptions stay presentation-local and reuse translated short copy without changing page leads.
- Desktop mega-menus fill the remaining viewport below the measured header and share bordered option tiles without promotional sidebars; wheel, touch movement or captured scroll dismisses either panel and restores page scrolling. Keep a stable root scrollbar gutter so locking page scrolling never shifts the header or page horizontally.
- Both desktop mega-menus dismiss on mouse movement over empty space in the viewport's bottom third, but preserve interaction over menu content so shorter screens retain access to every option.
- Header theme follows the section at the sticky header's lower edge using shared semantic surface classes, including the footer; open menus override it to white, and navigation, scrolling and resizing trigger remeasurement.
- BackToTop lives once in the root shell, appears after scrolling and respects reduced motion.
- ProcessSteps keeps all descriptions visible and previews cumulative progress on hover, focus, or tap; share this treatment across cooperation sections for consistent interaction.
- VideoGrid shares useDragScroll for mouse dragging with momentum instead of arrow buttons, retaining native touch/trackpad scrolling and keyboard browsing; never cancel vertical wheel events. Disable snapping during drag/coast to prevent jumps. Keep portrait images, overlaid figures, hover band and play tile, no campaign count. VideoCard mounts video only on play, one at a time.
- ReferenceShowcase handles homepage and related-case expanding strips and shares ReferenceDetails with StaticReferenceCard for the catalog; relatedShowcaseReferences excludes the current slug and fills from catalog priority to retain a consistent five-project selection.
- Static reference cards use one full-card link with a visual CTA, never nested links; only their existing statistic box gets cursorGlowHandlers and cursor-follow-glow. Carousel text bands and hero statistics/endorsements retain the shared light outside photos.
- Select homepage reference strips by curated original slugs in the content catalog, never by array position, so catalog changes do not alter the featured order.
- ReferenceShowcase reveals details only after strip expansion and hides them immediately on collapse, preventing visible text reflow during resizing.
- In an open ReferenceShowcase strip the photo fills the top region edge-to-edge and the text panel is a fixed-height band below it (never overlapping), so the copy never covers the image; the strip background matches the section so the band under the photo never flashes a lighter tone while expanding.
- The open ExpandingShowcase strip has a zoom button (bottom-right of the photo) that is always visible on the open strip and scales the photo 1.5× with the mouse steering transform-origin, eased per animation frame through refs (no per-move re-render) to keep panning smooth; leaving the strip resets zoom, so zoom never persists across strips.
- LanguageSwitcher sits after the header CTA and in the mobile menu; its controlled dropdown shares delayed pointer-leave handling across trigger and portal so hover selection remains reachable without losing touch or keyboard access. src/lib/i18n.ts maps offered language codes to HTML locales and lazily loaded src/content/i18n dictionaries keyed by exact source text; keep dictionary coverage aligned when changing offered languages and migrate retired saved codes.

- Linked service and resource cards reuse cardInteraction and cardArrow from site/ui.tsx so background-only hover and keyboard arrow reveal remain consistent; closing CTA bands reuse SectionHeading, and FAQ toggles use the design-system Button.
- Contact pages and embedded sections share ContactRow tiles and a contacts-left/form-right layout; the dedicated page keeps the extended LeadForm and billing details, and long addresses opt into wrapping.

- Client marquee marks use supplied color asset pointers in src/assets/clients, resolved in media.ts; keep approved optical widths and aspect ratios independent of replacement artwork so updates preserve strip sizing without recoloring or dimming.
- ClientLogoStrip adjusts the CSS loop playhead during pointer dragging, eases recent flick velocity back to normal playback, and stores per-mark optical widths with the media catalog, so release stays seamless and mixed logo shapes can be balanced individually.
- Card CTA labels reuse cardCta in site/ui.tsx for consistent hover/focus reveal without reflow.
- TrustBadges shares brand-preserving endorsement panels across heroes only; Footer renders its compact logo row separately so hero refinements never alter footer endorsements. Use the complete Google Partner asset in hero panels rather than rebuilding its lettering, and keep example imagery separate from existing rating facts.
- Hero bands share a solid token with the logo strip.

- Blog articles (275, imported from upvision.sk) live in the Lovable Cloud `articles` table, not in code, because the collection is large and keeps growing; pages read them through src/lib/articles.functions.ts with a public read-only client. Articles keep their original root-level addresses (/$slug), /tipy/$slug and /blog redirect permanently, and the Tipy list keeps topic and page in URL search params with server-side paging. Article images are CDN assets whose pointers sit in src/assets/blog; the table stores their URLs.
- Keep imported article translations in the public read-only `article_translations` table keyed by original slug and language, rather than enlarging the shared UI dictionaries with every article's body.
- Blog previews share ArticleByline for author and publication metadata so catalog and featured signatures stay consistent.
- One cookie banner (site/CookieConsent.tsx) reads and saves choices only through src/lib/consent.ts; src/lib/consent-defaults.js must stay the first head script in __root.tsx so consent defaults are set before any tag. Any new measuring or ad tool must be gated by canTrack/Consent Mode, added as a purpose in the banner, and described in src/content/legal/cookies.ts. Legal pages share LegalPage and keep the original addresses /informacna-povinnost-gdpr and /cookies, where the banner turns into a non-blocking bottom panel.
- Embedded maps require an explicit externalMedia grant through the shared consent module, independent of analytics and advertising; subscribe to consent changes to remove embeds on withdrawal, while modal consent keeps focus inside and policy pages remain readable.
- Typesetting lives in src/lib/typography.ts and is applied while elements are created: vite.config.ts adds a jsxImportSource pragma pointing app code at src/lib/jsx, so server and browser output match and hydration never mismatches (a post-hydration DOM pass broke hydration). Copy stays plain text; never hand-insert non-breaking characters. Prepositions bind to following words and e-shop forms use a non-breaking hyphen to prevent split words. Raw HTML goes through bindShortWordsInHtml, translated text is bound in the i18n pass, and dictionary lookups normalise non-breaking spaces and hyphens so translations still resolve.
- Industry cards and the solution selector's dark detail take their imagery from industryPhoto/solutionPhoto in src/lib/media.ts (keyed by industry number and solution slug), so every page using IndustriesGrid or SolutionsExplorer gets the same pictures; professional solution photography sits behind a dark readability wash and continues beneath the translucent blurred statistic/CTA band, which uses the shared cursor light.
- Homepage #audit uses LeadForm's `audit` variant so submission/consent fixes stay shared; it closes the page above OfficeMap without ContactSection or CtaBand. Audit CTAs retain #audit.
- Testimonials live in src/content/testimonials.ts and render via QuoteBlock/QuoteCard, so quotes never diverge between pages; StatsRow switches to a four-column dense layout for exactly four stats. Thousands groups in numbers are bound in typography.ts, never by hand.
- ServiceArea `proof` sits by `short`; ServicesEcosystem `detailed` shows both.

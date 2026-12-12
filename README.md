# Welcome to your Lovable project

This project was built with [Lovable](https://lovable.dev).

## Build with Lovable

Open your project in the [Lovable editor](https://lovable.dev) and keep building.

- **Ship faster**: describe what you want to build and Lovable handles the code.
- **Stay in sync**: connect the project to GitHub and every change made in Lovable is committed straight to your repository.
- **Full ownership**: this code is yours. Push to your repository and your changes sync back into Lovable, ready for your next prompt.

## Development

Prefer working locally? You need Node.js and npm — [install with nvm](https://github.com/nvm-sh/nvm#installing-and-updating).

```sh
git clone <this-repository-url>
cd <repository-name>
npm i
npm run dev
```

## Forms and environment variables

Every website form (the lead forms and the newsletter signup) posts JSON to one endpoint, `/api/public/forms`
(`src/routes/api/public/forms.ts`). It validates the input, drops honeypot hits, stores leads in `contact_leads` and
newsletter signups in `newsletter_subscribers` (Lovable Cloud), and notifies the project's owner about each lead.
No secret is ever used in browser code.

| Variable | Where | Purpose |
| --- | --- | --- |
| `VITE_SUPABASE_URL`, `VITE_SUPABASE_PUBLISHABLE_KEY` | browser build | Public backend address and key (articles, translations). |
| `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY` | server | The same values for server rendering. |
| `VITE_FORMS_ENDPOINT` | browser build, optional | Full URL of the forms endpoint. Leave unset when the site runs on Lovable hosting (same origin). When the frontend is hosted elsewhere (for example Vercel), set it to the Lovable-hosted endpoint, `https://upvisionnew.lovable.app/api/public/forms`, which allows cross-origin posts. |
| `SUPABASE_SERVICE_ROLE_KEY`, `LOVABLE_API_KEY` | Lovable hosting only | Used by the forms endpoint to store submissions and send the owner notification. Lovable Cloud provides them; they cannot be copied to another host, which is why the endpoint stays on Lovable hosting. |

## Built with

- TanStack Start
- TypeScript
- React
- Tailwind CSS

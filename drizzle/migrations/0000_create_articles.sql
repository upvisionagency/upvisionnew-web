CREATE TABLE public.articles (
  slug text PRIMARY KEY,
  title text NOT NULL,
  excerpt text NOT NULL DEFAULT '',
  topics text[] NOT NULL DEFAULT '{}',
  published_at timestamptz NOT NULL,
  minutes integer NOT NULL DEFAULT 1,
  image text NOT NULL DEFAULT '',
  body jsonb NOT NULL DEFAULT '[]'::jsonb
);
CREATE INDEX articles_published_at_idx ON public.articles (published_at DESC);
CREATE INDEX articles_topics_idx ON public.articles USING gin (topics);
GRANT SELECT ON public.articles TO anon, authenticated;
GRANT ALL ON public.articles TO service_role;
ALTER TABLE public.articles ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Anyone can read articles" ON public.articles FOR SELECT TO anon, authenticated USING (true);
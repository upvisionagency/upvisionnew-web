CREATE TABLE public.article_translations (
  slug text NOT NULL REFERENCES public.articles(slug) ON DELETE CASCADE,
  lang text NOT NULL CHECK (lang IN ('cs','en','ru')),
  summary jsonb NOT NULL DEFAULT '{}'::jsonb,
  entries jsonb NOT NULL DEFAULT '{}'::jsonb,
  PRIMARY KEY (slug, lang)
);
GRANT SELECT ON public.article_translations TO anon, authenticated;
GRANT ALL ON public.article_translations TO service_role;
ALTER TABLE public.article_translations ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Anyone can read article translations" ON public.article_translations FOR SELECT TO anon, authenticated USING (true);
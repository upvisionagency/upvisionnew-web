CREATE TABLE public.contact_leads (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at timestamptz NOT NULL DEFAULT now(),
  name text NOT NULL,
  email text NOT NULL,
  phone text,
  web text,
  industry text,
  goal text,
  message text,
  form_type text NOT NULL CHECK (form_type IN ('contact', 'audit', 'short', 'full')),
  page text NOT NULL DEFAULT '',
  lang text NOT NULL DEFAULT 'SK' CHECK (lang IN ('SK', 'CZ', 'EN', 'UA')),
  consent boolean NOT NULL
);
CREATE INDEX contact_leads_created_at_idx ON public.contact_leads (created_at DESC);
GRANT ALL ON public.contact_leads TO service_role;
ALTER TABLE public.contact_leads ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Server manages contact leads" ON public.contact_leads FOR ALL TO service_role USING (true) WITH CHECK (true);

CREATE TABLE public.newsletter_subscribers (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at timestamptz NOT NULL DEFAULT now(),
  email text NOT NULL UNIQUE,
  page text NOT NULL DEFAULT '',
  lang text NOT NULL DEFAULT 'SK' CHECK (lang IN ('SK', 'CZ', 'EN', 'UA')),
  consent boolean NOT NULL,
  status text NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'confirmed', 'unsubscribed')),
  confirm_token uuid NOT NULL DEFAULT gen_random_uuid() UNIQUE,
  confirmed_at timestamptz
);
GRANT ALL ON public.newsletter_subscribers TO service_role;
ALTER TABLE public.newsletter_subscribers ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Server manages newsletter subscribers" ON public.newsletter_subscribers FOR ALL TO service_role USING (true) WITH CHECK (true);
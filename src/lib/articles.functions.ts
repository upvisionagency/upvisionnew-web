import { createServerFn } from "@tanstack/react-start";
import { z } from "zod";
import { fetchArticle, fetchArticlePage, fetchLatestArticle } from "./articles.server";

export const getLatestArticle = createServerFn({ method: "GET" }).handler(async () => fetchLatestArticle());

export const getArticlePage = createServerFn({ method: "GET" })
  .inputValidator((input) => z.object({ topic: z.string().max(60).optional(), page: z.number().int().optional() }).parse(input))
  .handler(async ({ data }) => fetchArticlePage(data.topic, data.page ?? 1));

export const getArticle = createServerFn({ method: "GET" })
  .inputValidator((input) => z.object({ slug: z.string().regex(/^[a-z0-9-]{1,200}$/) }).parse(input))
  .handler(async ({ data }) => fetchArticle(data.slug));

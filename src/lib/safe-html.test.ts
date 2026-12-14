import { describe, expect, it } from "vitest";
import { sanitizeInlineHtml } from "./safe-html";

describe("sanitizeInlineHtml", () => {
  it("keeps the formatting articles use", () => {
    const html = 'Text <strong>bold</strong>, <em>em</em>, <code>x</code><br/> <a href="https://www.upvision.sk/kontakt">link</a> &amp; more';
    expect(sanitizeInlineHtml(html)).toBe('Text <strong>bold</strong>, <em>em</em>, <code>x</code><br> <a href="https://www.upvision.sk/kontakt">link</a> &amp; more');
  });
  it("keeps new-tab links safe", () => {
    expect(sanitizeInlineHtml('<a href="https://example.com/" target="_blank" rel="noopener noreferrer">x</a>')).toBe('<a href="https://example.com/" target="_blank" rel="noopener noreferrer">x</a>');
    expect(sanitizeInlineHtml('<a href="https://example.com/" target="_blank">x</a>')).toBe('<a href="https://example.com/" target="_blank" rel="noopener noreferrer">x</a>');
  });
  it("drops scripts, handlers and dangerous links", () => {
    expect(sanitizeInlineHtml('<script>alert(1)</script>hi')).toBe("alert(1)hi");
    expect(sanitizeInlineHtml('<img src=x onerror=alert(1)>ok')).toBe("ok");
    expect(sanitizeInlineHtml('<strong onclick="x()">a</strong>')).toBe("<strong>a</strong>");
    expect(sanitizeInlineHtml('<a href="javascript:alert(1)">a</a>')).toBe("<a>a</a>");
    expect(sanitizeInlineHtml('<a href="jav&#x09;ascript:alert(1)">a</a>')).toBe("<a>a</a>");
    expect(sanitizeInlineHtml('<a href="//evil.example">a</a>')).toBe("<a>a</a>");
    expect(sanitizeInlineHtml('<a href="/x" onmouseover="y()">a</a>')).toBe('<a href="/x">a</a>');
  });
  it("escapes stray angle brackets", () => {
    expect(sanitizeInlineHtml("a < b > c")).toBe("a &lt; b &gt; c");
  });
});

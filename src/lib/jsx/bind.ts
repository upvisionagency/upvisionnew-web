import { bindShortWords } from "../typography";

/** Elements whose text is data rather than typeset copy. */
const RAW = new Set(["textarea", "title", "script", "style", "option"]);

/**
 * Applies the line-break rule to literal text children while elements are created,
 * so the server and the browser render the same characters and hydration never mismatches.
 */
export function bindChildren<P>(type: unknown, props: P): P {
  if (!props || typeof props !== "object" || (typeof type === "string" && RAW.has(type))) return props;
  const children = (props as { children?: unknown }).children;
  if (typeof children === "string") {
    const bound = bindShortWords(children);
    return bound === children ? props : { ...props, children: bound };
  }
  if (Array.isArray(children)) {
    let changed = false;
    const next = children.map((child: unknown) => {
      if (typeof child !== "string") return child;
      const bound = bindShortWords(child);
      if (bound !== child) changed = true;
      return bound;
    });
    return changed ? { ...props, children: next } : props;
  }
  return props;
}

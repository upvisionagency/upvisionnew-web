// Stands in for react/jsx-runtime in app code (wired in vite.config.ts) to typeset text children.
import * as runtime from "react/jsx-runtime";
import { bindChildren } from "./bind";

export const Fragment = runtime.Fragment;
export const jsx: typeof runtime.jsx = (type, props, key) => runtime.jsx(type, bindChildren(type, props), key);
export const jsxs: typeof runtime.jsxs = (type, props, key) => runtime.jsxs(type, bindChildren(type, props), key);

// Development counterpart of ./jsx-runtime.ts.
import * as runtime from "react/jsx-dev-runtime";
import { bindChildren } from "./bind";

export const Fragment = runtime.Fragment;
export const jsxDEV: typeof runtime.jsxDEV = (type, props, ...rest) => runtime.jsxDEV(type, bindChildren(type, props), ...rest);

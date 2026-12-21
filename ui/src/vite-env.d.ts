// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Overrides the artifact base path. Defaults to `/artifacts`. */
  readonly VITE_ARTIFACT_BASE?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}

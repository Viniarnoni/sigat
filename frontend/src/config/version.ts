/** Versão canônica do frontend — manter sincronizada com package.json */
export const FRONTEND_VERSION = '1.1.1';

export const API_BASE_URL =
  import.meta.env.VITE_API_URL ?? 'http://localhost:8000';

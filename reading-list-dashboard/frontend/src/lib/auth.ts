import api from "./api";

export interface User {
  id: number;
  full_name: string;
  email: string;
  role: string;
  annual_reading_goal: number;
  preferred_genres: string | null;
  preferred_provider: string | null;
  is_active: boolean;
  created_at: string;
}

export interface AuthTokens {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export async function registerUser(data: {
  full_name: string;
  email: string;
  password: string;
}): Promise<User> {
  const res = await api.post("/auth/register", data);
  return res.data;
}

export async function loginUser(data: {
  email: string;
  password: string;
}): Promise<AuthTokens> {
  const res = await api.post("/auth/login", data);
  const tokens = res.data;
  localStorage.setItem("access_token", tokens.access_token);
  localStorage.setItem("refresh_token", tokens.refresh_token);
  return tokens;
}

export async function getCurrentUser(): Promise<User> {
  const res = await api.get("/auth/me");
  return res.data;
}

export function logout() {
  localStorage.removeItem("access_token");
  localStorage.removeItem("refresh_token");
  window.location.href = "/login";
}

export function isAuthenticated(): boolean {
  if (typeof window === "undefined") return false;
  return !!localStorage.getItem("access_token");
}

"use client";
import { create } from "zustand";
import { User, getCurrentUser, loginUser, registerUser, logout as doLogout } from "@/lib/auth";

interface AuthState {
  user: User | null;
  loading: boolean;
  setUser: (user: User | null) => void;
  fetchUser: () => Promise<void>;
  login: (email: string, password: string) => Promise<void>;
  register: (full_name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
}

export const useAuth = create<AuthState>((set) => ({
  user: null,
  loading: true,
  setUser: (user) => set({ user }),
  fetchUser: async () => {
    try {
      set({ loading: true });
      const user = await getCurrentUser();
      set({ user, loading: false });
    } catch {
      set({ user: null, loading: false });
    }
  },
  login: async (email: string, password: string) => {
    await loginUser({ email, password });
    const user = await getCurrentUser();
    set({ user });
  },
  register: async (full_name: string, email: string, password: string) => {
    await registerUser({ full_name, email, password });
    await loginUser({ email, password });
    const user = await getCurrentUser();
    set({ user });
  },
  logout: () => {
    set({ user: null });
    doLogout();
  },
}));

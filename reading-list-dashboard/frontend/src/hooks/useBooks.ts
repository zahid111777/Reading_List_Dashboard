"use client";
import { useState, useEffect, useCallback } from "react";
import api from "@/lib/api";

export interface Book {
  id: number;
  user_id: number;
  open_library_id: string | null;
  title: string;
  author: string;
  author_gender: string | null;
  author_nationality: string | null;
  genre: string | null;
  subgenre: string | null;
  cover_url: string | null;
  total_pages: number | null;
  published_year: number | null;
  isbn: string | null;
  description: string | null;
  created_at: string;
}

export interface ReadingLog {
  id: number;
  user_id: number;
  book_id: number;
  status: string;
  start_date: string | null;
  finish_date: string | null;
  days_to_read: number | null;
  pages_per_day: number | null;
  rating: number | null;
  review: string | null;
  is_reread: boolean;
  created_at: string;
  updated_at: string;
}

export function useBooks() {
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchBooks = useCallback(async () => {
    try {
      setLoading(true);
      const res = await api.get("/books");
      setBooks(res.data);
    } catch (err) {
      console.error("Failed to fetch books", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchBooks();
  }, [fetchBooks]);

  const addBook = async (book: Partial<Book>) => {
    const res = await api.post("/books", book);
    setBooks((prev) => [res.data, ...prev]);
    return res.data;
  };

  const deleteBook = async (id: number) => {
    await api.delete(`/books/${id}`);
    setBooks((prev) => prev.filter((b) => b.id !== id));
  };

  const updateBook = async (id: number, data: Partial<Book>) => {
    const res = await api.put(`/books/${id}`, data);
    setBooks((prev) => prev.map((b) => (b.id === id ? res.data : b)));
    return res.data;
  };

  return { books, loading, fetchBooks, addBook, deleteBook, updateBook };
}

export function useLogs() {
  const [logs, setLogs] = useState<ReadingLog[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchLogs = useCallback(async (status?: string) => {
    try {
      setLoading(true);
      const url = status ? `/logs?status=${status}` : "/logs";
      const res = await api.get(url);
      setLogs(res.data);
    } catch (err) {
      console.error("Failed to fetch logs", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchLogs();
  }, [fetchLogs]);

  const createLog = async (data: Partial<ReadingLog>) => {
    const res = await api.post("/logs", data);
    setLogs((prev) => [res.data, ...prev]);
    return res.data;
  };

  const updateLog = async (id: number, data: Partial<ReadingLog>) => {
    const res = await api.put(`/logs/${id}`, data);
    setLogs((prev) => prev.map((l) => (l.id === id ? res.data : l)));
    return res.data;
  };

  return { logs, loading, fetchLogs, createLog, updateLog };
}

"use client";
import { useState, useCallback } from "react";
import api from "@/lib/api";

export function useAnalytics() {
  const [overview, setOverview] = useState<any>(null);
  const [monthly, setMonthly] = useState<any>(null);
  const [diversity, setDiversity] = useState<any>(null);
  const [speed, setSpeed] = useState<any>(null);
  const [ratings, setRatings] = useState<any>(null);
  const [currentlyReading, setCurrentlyReading] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchAll = useCallback(async () => {
    try {
      setLoading(true);
      const [o, m, d, s, r, c] = await Promise.all([
        api.get("/analytics/overview"),
        api.get("/analytics/monthly"),
        api.get("/analytics/diversity"),
        api.get("/analytics/speed"),
        api.get("/analytics/ratings"),
        api.get("/analytics/currently-reading"),
      ]);
      setOverview(o.data);
      setMonthly(m.data);
      setDiversity(d.data);
      setSpeed(s.data);
      setRatings(r.data);
      setCurrentlyReading(Array.isArray(c.data) ? c.data : []);
    } catch (err) {
      console.error("Failed to fetch analytics", err);
    } finally {
      setLoading(false);
    }
  }, []);

  return { overview, monthly, diversity, speed, ratings, currentlyReading, loading, fetchAll };
}

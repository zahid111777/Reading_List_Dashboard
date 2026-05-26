"use client";
import { motion, AnimatePresence } from "framer-motion";
import { useState } from "react";
import { ChevronLeft, ChevronRight } from "lucide-react";

interface WrappedCardProps {
  cards: { title: string; value: string; emoji: string; color: string }[];
  narrative?: string;
}

export default function WrappedCard({ cards, narrative }: WrappedCardProps) {
  const [current, setCurrent] = useState(0);

  const allSlides = [
    ...cards,
    ...(narrative
      ? [{ title: "Your Year in Words", value: narrative, emoji: "📝", color: "#8B4513" }]
      : []),
  ];

  const next = () => setCurrent((c) => (c + 1) % allSlides.length);
  const prev = () => setCurrent((c) => (c - 1 + allSlides.length) % allSlides.length);

  const slide = allSlides[current];

  return (
    <div className="relative">
      <AnimatePresence mode="wait">
        <motion.div
          key={current}
          initial={{ opacity: 0, x: 50 }}
          animate={{ opacity: 1, x: 0 }}
          exit={{ opacity: 0, x: -50 }}
          transition={{ duration: 0.3 }}
          className="bg-gradient-to-br from-[#1E293B] to-[#0F172A] rounded-2xl p-10 text-white min-h-[350px] flex flex-col items-center justify-center text-center"
        >
          <span className="text-5xl mb-4">{slide.emoji}</span>
          <h3 className="text-xl font-medium text-gray-300 mb-2">{slide.title}</h3>
          {slide.title === "Your Year in Words" ? (
            <p className="text-sm text-gray-300 max-w-lg leading-relaxed">{slide.value}</p>
          ) : (
            <p
              className="text-5xl font-bold"
              style={{ color: slide.color }}
            >
              {slide.value}
            </p>
          )}
        </motion.div>
      </AnimatePresence>

      <div className="flex items-center justify-between mt-4">
        <button
          onClick={prev}
          className="p-2 bg-white rounded-full shadow hover:shadow-md transition-shadow"
        >
          <ChevronLeft className="w-5 h-5" />
        </button>
        <div className="flex gap-1">
          {allSlides.map((_, i) => (
            <div
              key={i}
              className={`w-2 h-2 rounded-full transition-colors ${
                i === current ? "bg-[#8B4513]" : "bg-gray-300"
              }`}
            />
          ))}
        </div>
        <button
          onClick={next}
          className="p-2 bg-white rounded-full shadow hover:shadow-md transition-shadow"
        >
          <ChevronRight className="w-5 h-5" />
        </button>
      </div>
    </div>
  );
}

"use client";
import { useState } from "react";
import MoodSelector from "@/components/MoodSelector";
import RecommendationCard from "@/components/RecommendationCard";
import api from "@/lib/api";
import { MessageSquare, Send } from "lucide-react";

export default function InsightsPage() {
  const [recommendations, setRecommendations] = useState<any[]>([]);
  const [mood, setMood] = useState("");
  const [loading, setLoading] = useState(false);
  const [question, setQuestion] = useState("");
  const [qaAnswer, setQaAnswer] = useState("");
  const [qaLoading, setQaLoading] = useState(false);

  const handleMood = async (selectedMood: string) => {
    setMood(selectedMood);
    setLoading(true);
    try {
      const res = await api.post("/insights/recommend", { mood: selectedMood });
      setRecommendations(res.data.recommendations || []);
    } catch (err) {
      console.error("Recommendations failed", err);
    } finally {
      setLoading(false);
    }
  };

  const handleQA = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim()) return;
    setQaLoading(true);
    try {
      const res = await api.post("/insights/qa", { question });
      setQaAnswer(res.data.answer);
    } catch {
      setQaAnswer("Sorry, I couldn't answer that. Try again.");
    } finally {
      setQaLoading(false);
    }
  };

  return (
    <div className="space-y-6 max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold text-[#1E293B]">AI Insights</h1>

      {/* Mood Recommendations */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
        <h2 className="text-lg font-semibold text-[#1E293B] mb-4">
          What are you in the mood for?
        </h2>
        <MoodSelector onSelect={handleMood} loading={loading} />
      </div>

      {/* Results */}
      {loading && (
        <div className="flex items-center justify-center h-32">
          <div className="flex items-center gap-3 text-[#8B4513]">
            <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-[#8B4513]"></div>
            <span className="text-sm">Finding perfect books for your &quot;{mood}&quot; mood...</span>
          </div>
        </div>
      )}

      {recommendations.length > 0 && !loading && (
        <div className="space-y-4">
          <h3 className="text-sm font-medium text-gray-500 uppercase tracking-wide">
            Recommendations for &quot;{mood}&quot;
          </h3>
          {recommendations.map((rec, i) => (
            <RecommendationCard key={i} {...rec} />
          ))}
        </div>
      )}

      {/* Q&A */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
        <h2 className="text-lg font-semibold text-[#1E293B] mb-4 flex items-center gap-2">
          <MessageSquare className="w-5 h-5" />
          Ask About Your Reading
        </h2>
        <form onSubmit={handleQA} className="flex gap-2">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="e.g., What genre do I rate highest? Am I on track for my goal?"
            className="flex-1 border border-gray-300 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
          />
          <button
            type="submit"
            disabled={qaLoading || !question.trim()}
            className="px-4 py-2.5 bg-[#8B4513] text-white rounded-lg hover:bg-[#7A3C11] disabled:opacity-50 transition-colors"
          >
            {qaLoading ? (
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
            ) : (
              <Send className="w-4 h-4" />
            )}
          </button>
        </form>
        {qaAnswer && (
          <div className="mt-4 p-4 bg-[#FEFCE8] rounded-lg border border-[#F59E0B]/20">
            <p className="text-sm text-[#1E293B] whitespace-pre-line">{qaAnswer}</p>
          </div>
        )}
      </div>
    </div>
  );
}

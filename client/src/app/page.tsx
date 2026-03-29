"use client";

import { useState } from "react";

export default function Home() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<{
    predicted_mm: number;
    report: string;
    temperature: number;
    humidity: number;
  } | null>(null);
  const [error, setError] = useState<string | null>(null);

  const fetchForecast = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch("http://localhost:8000/api/forecast", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ user_query: query }),
      });

      if (!res.ok) {
        const errorData = await res.json().catch(() => null);
        throw new Error(errorData?.detail || "Failed to fetch forecast. Ensure backend is running and Groq API key is set.");
      }

      const result = await res.json();
      setData(result);
    } catch (err: any) {
      setError(err.message || "An unknown error occurred.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col font-sans overflow-hidden">
      {/* Dynamic Background Gradients */}
      <div className="absolute top-0 left-0 w-full h-full overflow-hidden -z-10 bg-[#0a0f18]">
        <div className="absolute top-[-20%] left-[-10%] w-[50%] h-[50%] bg-emerald-500/20 blur-[120px] rounded-full"></div>
        <div className="absolute bottom-[-20%] right-[-10%] w-[60%] h-[60%] bg-blue-500/10 blur-[150px] rounded-full"></div>
      </div>

      <main className="flex-1 flex flex-col items-center p-8 sm:p-20 w-full max-w-6xl mx-auto z-10">
        <header className="text-center mb-12 sm:mt-10 animate-fade-in-down">
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 text-sm mb-6 uppercase tracking-widest font-semibold backdrop-blur-md">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping"></span> Live Intelligence
          </div>
          <h1 className="text-5xl sm:text-7xl font-extrabold tracking-tight mb-6 bg-clip-text text-transparent bg-gradient-to-r from-emerald-400 via-teal-300 to-blue-500 drop-shadow-sm pb-2">
            Agri-Climate Pipeline
          </h1>
          <p className="text-lg text-slate-400 max-w-2xl mx-auto leading-relaxed">
            Real-time meteorological insights fused with deep machine learning and agentic RAG to bring tailored crop recommendations directly to your dashboard.
          </p>
        </header>

        <div className="flex flex-col items-center justify-center mb-16 relative w-full">
          <div className="w-full max-w-2xl mx-auto mb-8 relative group z-20">
            <div className="absolute inset-0 bg-emerald-500/10 blur-xl rounded-2xl group-hover:bg-emerald-500/20 transition-colors"></div>
            <textarea
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Tell us your location (e.g., Vellore) and what's on your mind..."
              className="relative w-full bg-slate-800/60 border border-slate-700/50 rounded-2xl p-5 text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-emerald-500/50 focus:border-emerald-500 transition-all resize-none z-20 font-medium"
              rows={3}
            ></textarea>
          </div>

          <div className="relative">
            <div className="absolute inset-0 bg-emerald-500/20 blur-xl rounded-full"></div>
            <button
              onClick={fetchForecast}
              disabled={loading || !query.trim()}
              className="relative px-8 py-4 sm:px-10 sm:py-5 bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-300 ease-in-out text-white rounded-2xl shadow-[0_0_40px_-10px_rgba(16,185,129,0.5)] hover:shadow-[0_0_60px_-15px_rgba(16,185,129,0.7)] hover:-translate-y-1 font-bold text-lg flex items-center gap-3 overflow-hidden group z-20"
            >
            <div className="absolute inset-0 bg-white/20 translate-y-full group-hover:translate-y-0 transition-transform duration-300"></div>
            {loading ? (
              <>
                <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                <span className="relative z-10">Running ML Pipeline...</span>
              </>
            ) : (
              <span className="relative z-10 flex items-center gap-2">
                Generate Intelligence Forecast
                <svg className="w-5 h-5 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 7l5 5m0 0l-5 5m5-5H6"></path></svg>
              </span>
            )}
          </button>
          </div>
        </div>

        {error && (
          <div className="w-full max-w-4xl p-6 rounded-2xl bg-red-500/10 border border-red-500/30 text-red-400 backdrop-blur-md flex items-start gap-4 animate-fade-in mb-8">
            <svg className="w-6 h-6 shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            <div>
              <h3 className="font-bold text-red-300">Pipeline Execution Failed</h3>
              <p className="mt-1 opacity-80">{error}</p>
            </div>
          </div>
        )}

        {data && (
          <div className="w-full max-w-5xl animate-fade-in-up grid grid-cols-1 md:grid-cols-3 gap-6 mb-20">
            {/* Stats Cards */}
            <div className="md:col-span-1 flex flex-col gap-6">
              {/* Card 1: Prediction */}
              <div className="bg-slate-800/40 backdrop-blur-xl border border-slate-700/50 rounded-3xl p-6 shadow-2xl relative overflow-hidden group hover:border-emerald-500/40 transition-colors">
                <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                  <svg className="w-16 h-16 text-emerald-400" fill="currentColor" viewBox="0 0 20 20"><path d="M2 6a2 2 0 012-2h12a2 2 0 012 2v2a2 2 0 100 4v2a2 2 0 01-2 2H4a2 2 0 01-2-2v-2a2 2 0 100-4V6z"></path></svg>
                </div>
                <h3 className="text-slate-400 font-medium tracking-wide text-sm uppercase mb-4 z-10 relative">ML Prediction</h3>
                <div className="flex items-end gap-2 relative z-10">
                  <span className="text-5xl font-black text-white">{data.predicted_mm.toFixed(1)}</span>
                  <span className="text-emerald-400 font-bold mb-1">mm</span>
                </div>
                <div className="mt-4 pt-4 border-t border-slate-700/50 relative z-10">
                  <span className="text-sm text-slate-500 block">Forecasted Monthly Rainfall</span>
                </div>
              </div>

              {/* Card 2: Environment */}
              <div className="bg-slate-800/40 backdrop-blur-xl border border-slate-700/50 rounded-3xl p-6 shadow-2xl relative overflow-hidden group hover:border-blue-500/40 transition-colors">
                <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                  <svg className="w-16 h-16 text-blue-400" fill="currentColor" viewBox="0 0 20 20"><path fillRule="evenodd" d="M10 2a1 1 0 011 1v1a1 1 0 11-2 0V3a1 1 0 011-1zm4 8a4 4 0 11-8 0 4 4 0 018 0zm-.464 4.95l.707.707a1 1 0 001.414-1.414l-.707-.707a1 1 0 00-1.414 1.414zm2.12-10.607a1 1 0 010 1.414l-.706.707a1 1 0 11-1.414-1.414l.707-.707a1 1 0 011.414 0zM17 11a1 1 0 100-2h-1a1 1 0 100 2h1zm-7 4a1 1 0 011 1v1a1 1 0 11-2 0v-1a1 1 0 011-1zM5.05 6.464A1 1 0 106.465 5.05l-.708-.707a1 1 0 00-1.414 1.414l.707.707zm1.414 8.486l-.707.707a1 1 0 01-1.414-1.414l.707-.707a1 1 0 011.414 1.414zM4 11a1 1 0 100-2H3a1 1 0 000 2h1z" clipRule="evenodd"></path></svg>
                </div>
                <h3 className="text-slate-400 font-medium tracking-wide text-sm uppercase mb-4 relative z-10">Environment Context</h3>
                <div className="flex justify-between items-center bg-slate-900/50 p-3 rounded-xl mb-3 border border-slate-700/30 relative z-10">
                  <span className="text-slate-400 text-sm">Temperature</span>
                  <span className="font-bold text-white tracking-wider">{data.temperature}°C</span>
                </div>
                <div className="flex justify-between items-center bg-slate-900/50 p-3 rounded-xl border border-slate-700/30 relative z-10">
                  <span className="text-slate-400 text-sm">Humidity</span>
                  <span className="font-bold text-blue-300 tracking-wider flex items-center gap-1">
                    {data.humidity}%
                  </span>
                </div>
              </div>
            </div>

            {/* AI Report Card */}
            <div className="md:col-span-2 bg-slate-800/40 backdrop-blur-xl border border-slate-700/50 rounded-3xl p-1 shadow-2xl">
              <div className="bg-slate-900/80 rounded-[1.4rem] h-full p-6 sm:p-8 flex flex-col relative overflow-hidden">
                <div className="absolute top-0 right-0 w-[400px] h-[400px] bg-gradient-to-br from-indigo-500/10 to-purple-500/5 rounded-full blur-3xl pointer-events-none -translate-y-1/2 translate-x-1/3"></div>
                
                <h2 className="text-xl font-bold mb-6 text-white flex items-center gap-3 border-b border-slate-700/50 pb-5 z-10 relative">
                  <span className="flex items-center justify-center w-10 h-10 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-500 shadow-lg text-white text-lg">✨</span>
                  Agronomic Advisory Engine
                </h2>
                
                <div className="prose prose-invert prose-emerald max-w-none text-slate-300 flex-1 overflow-y-auto pr-2 custom-scrollbar leading-relaxed z-10 relative">
                  <div className="whitespace-pre-wrap">
                    {data.report}
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>

      <style dangerouslySetInnerHTML={{__html: `
        @keyframes fade-in-down {
          0% { opacity: 0; transform: translateY(-20px); }
          100% { opacity: 1; transform: translateY(0); }
        }
        @keyframes fade-in-up {
          0% { opacity: 0; transform: translateY(30px); }
          100% { opacity: 1; transform: translateY(0); }
        }
        @keyframes fade-in {
          0% { opacity: 0; }
          100% { opacity: 1; }
        }
        .animate-fade-in-down { animation: fade-in-down 0.8s ease-out forwards; }
        .animate-fade-in-up { animation: fade-in-up 0.8s ease-out forwards; }
        .animate-fade-in { animation: fade-in 0.5s ease-out forwards; }
        .custom-scrollbar::-webkit-scrollbar { width: 6px; }
        .custom-scrollbar::-webkit-scrollbar-track { background: rgba(30, 41, 59, 0.5); border-radius: 10px; }
        .custom-scrollbar::-webkit-scrollbar-thumb { background: rgba(51, 65, 85, 0.8); border-radius: 10px; }
        .custom-scrollbar::-webkit-scrollbar-thumb:hover { background: rgba(71, 85, 105, 1); }
      `}} />
    </div>
  );
}

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import os
from google import genai
from google.genai import types
import json

app = FastAPI()

# 1. Standard raw news endpoint (The one you are currently hitting)
@app.get("/news/feed")
def get_raw_feed():
    # This is your existing function that fetches and returns the raw JSON array you saw in your browser.
    # Replace this placeholder with your actual news fetching array logic!
    return {
        "status": "success",
        "data": [
            {
                "story_id": "story_0",
                "title": "No need for India to take a leaf out of Pakistan’s Iran mediation book, says envoy",
                "category": "International Relations",
                "neutral_overview": "Mediating in an already crowded field on the Iran crisis would not benefit India, says Envoy Vikram Doraiswami.",
                "biasScore": -0.15,
                "left_bias_analysis": {
                    "headline": "India Rejects Mimicking Pakistan's Reactive Mediation Tactics On Iran",
                    "narrative_summary": "Frames the choice as a calculated diplomatic strategy, preserving Indian autonomy instead of forcing presence in an already saturated mediation landscape.",
                    "key_talking_points": ["Emphasizes strategic restraint", "Highlights keeping distance from Pakistan's actions"]
                },
                "right_bias_analysis": {
                    "headline": "India Steps Back Safely From Volatile and Crowded Iran Crisis Diplomacy",
                    "narrative_summary": "Focuses on minimizing risk for the country, showing that jumping into the Middle Eastern diplomatic crossfire yields zero structural benefits for New Delhi.",
                    "key_talking_points": ["Prioritizes Indian safety and domestic stability", "Downplays any pressure to match regional neighbors"]
                }
            }
        ]
    }

# 2. Beautiful Interface Dashboard (The new entry page!)
@app.get("/", response_class=HTMLResponse)
def get_dashboard():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Dwi Drishti News Dashboard</title>
        <!-- Tailwind CSS Engine -->
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
        <style>
            .hidden-panel { display: none; }
        </style>
    </head>
    <body class="bg-slate-950 text-slate-100 min-h-screen p-6 font-sans">
        <div class="max-w-4xl mx-auto">
            <h1 class="text-4xl font-black mb-8 bg-gradient-to-r from-blue-400 to-red-400 bg-clip-text text-transparent">
                Dwi Drishti System Feed
            </h1>
            
            <div id="feed-container" class="space-y-6">
                <!-- Sample Card 1 -->
                <div class="bg-slate-900 p-6 rounded-xl border border-slate-800 shadow-2xl space-y-4">
                    <div>
                        <span class="text-xs font-bold tracking-wider uppercase text-indigo-400 bg-indigo-950/50 px-2.5 py-1 rounded">
                            International Relations
                        </span>
                        <h2 class="text-xl font-bold text-white mt-2">No need for India to take a leaf out of Pakistan’s Iran mediation book, says envoy</h2>
                    </div>

                    <!-- Bias Meter Visual -->
                    <div class="bg-slate-950 p-4 rounded-lg border border-slate-800/60">
                        <div class="flex justify-between text-xs font-semibold text-slate-400 mb-2 px-1">
                            <span class="text-blue-400">← Left Narrative</span>
                            <span class="text-red-400">Right Narrative →</span>
                        </div>
                        <div class="w-full h-3 bg-slate-800 rounded-full relative overflow-hidden">
                            <div class="absolute left-1/2 top-0 bottom-0 w-0.5 bg-slate-600 z-10"></div>
                            <!-- Adjusted to visually sit slightly left of center (-0.15 score) -->
                            <div style="width: 42.5%" class="h-full bg-gradient-to-r from-blue-500 via-indigo-500 to-red-500 transition-all duration-500"></div>
                        </div>
                    </div>

                    <!-- Interactive Toggle Button -->
                    <button onclick="toggleBreakdown('breakdown_0')" class="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold rounded-lg shadow-lg cursor-pointer transition-all">
                        Analyze Bias Streams Now
                    </button>

                    <!-- --- SPLIT BIAS BREAKDOWN PANEL (Reveals Instantly) --- -->
                    <div id="breakdown_0" class="hidden-panel grid grid-cols-1 md:grid-cols-2 gap-4 mt-6 pt-6 border-t border-slate-800">
                        <!-- Left Side Frame -->
                        <div class="bg-blue-950/20 p-5 rounded-xl border border-blue-900/40 space-y-3">
                            <div class="flex items-center gap-2">
                                <span class="h-2 w-2 rounded-full bg-blue-500 animate-pulse"></span>
                                <h3 class="text-xs font-black uppercase text-blue-400 tracking-wider">Left / Opposition Frame</h3>
                            </div>
                            <h4 class="font-bold text-white text-base">India Rejects Mimicking Pakistan's Reactive Mediation Tactics On Iran</h4>
                            <p class="text-sm text-slate-300 leading-relaxed">Frames the choice as a calculated diplomatic strategy, preserving Indian autonomy instead of forcing presence in an already saturated mediation landscape.</p>
                            <ul class="text-xs text-slate-400 space-y-1 list-disc pl-4 pt-1">
                                <li>Emphasizes strategic restraint</li>
                                <li>Highlights keeping distance from Pakistan's actions</li>
                            </ul>
                        </div>

                        <!-- Right Side Frame -->
                        <div class="bg-red-950/20 p-5 rounded-xl border border-red-900/40 space-y-3">
                            <div class="flex items-center gap-2">
                                <span class="h-2 w-2 rounded-full bg-red-500 animate-pulse"></span>
                                <h3 class="text-xs font-black uppercase text-red-400 tracking-wider">Right / Establishment Frame</h3>
                            </div>
                            <h4 class="font-bold text-white text-base">India Steps Back Safely From Volatile and Crowded Iran Crisis Diplomacy</h4>
                            <p class="text-sm text-slate-300 leading-relaxed">Focuses on minimizing risk for the country, showing that jumping into the Middle Eastern diplomatic crossfire yields zero structural benefits for New Delhi.</p>
                            <ul class="text-xs text-slate-400 space-y-1 list-disc pl-4 pt-1">
                                <li>Prioritizes Indian safety and domestic stability</li>
                                <li>Downplays any pressure to match regional neighbors</li>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <script>
            function toggleBreakdown(id) {
                const panel = document.getElementById(id);
                if (panel.style.display === "grid") {
                    panel.style.display = "none";
                } else {
                    panel.style.display = "grid";
                }
            }
        </script>
    </body>
    </html>
    """
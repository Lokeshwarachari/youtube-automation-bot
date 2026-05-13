YouTube Automation Bot — INNER FIRE
An end-to-end automated YouTube Shorts bot that generates, produces, and uploads motivational videos fully hands-free using n8n, AI, and FFmpeg.
What It Does

Script Generation — Uses Groq LLaMA 3.3 to write raw, high-retention motivational narration between 200-220 words across 5 rotating formats
Stock Footage Download — Pulls 12 portrait-oriented clips from Pexels API matched to the script topic and keywords
AI Voiceover — Generates speech using Kokoro TTS with the am_adam voice at 0.95 speed for a deep, controlled delivery
Video Production — Stitches footage using FFmpeg with warm color grading, Ken Burns zoom, and 6 AI-generated punch overlays timed across the video
Caption Burning — Syncs captions word-by-word using Whisper AI with gold highlight on the current spoken word
YouTube Upload — Automatically uploads the final video with title, description, and scheduled publishing

Tech Stack
ToolPurposen8n (self-hosted)Workflow automationGroq LLaMA 3.3 70BScript generation and overlay textKokoro ONNX TTSAI voiceoverPexels APIStock video and image downloadFFmpegVideo stitching, color grading, overlaysWhisper AIWord-level caption synchronizationYouTube Data APIAutomated upload and scheduling
Files

motivation-bot.json — Import this into n8n to get the complete workflow
whisper_sync.py — Whisper transcription script used for caption timing

Setup

Install n8n self-hosted
Import motivation-bot.json into n8n
Replace YOUR_PEXELS_API_KEY_HERE with your Pexels API key
Replace YOUR_GROQ_API_KEY_HERE with your Groq API key
Connect your YouTube account under n8n credentials
Install Python dependencies: kokoro-onnx, soundfile, whisper
Place bg_music.mp3 in your working directory
Run the workflow manually from the n8n dashboard

Output Specifications

Resolution: 1080x1920 (YouTube Shorts format)
Duration: approximately 65 seconds
Captions: gold word-by-word highlight synced to voiceover
Overlays: 6 motivational phrases timed across the video
Branding: INNER FIRE channel tag displayed in the final 4 seconds

Built by Lokeshwarachari — a self-taught developer building automated content systems from scratch.

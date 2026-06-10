# Agentic AI Image Generation System (CrewAI + Gemini + Imagen)

An **Agentic AI Image Creation Pipeline** built using **CrewAI** and **Google Gemini API**, where multiple AI agents collaborate to:

Enhance a user’s idea into a cinematic prompt  
Generate an AI image using **Imagen-4**  
Save the final result as `output.png`

---

## Project Overview

This project demonstrates an **Agent-based AI workflow** for creative image generation.

Instead of directly generating an image from a simple prompt, the system uses **two intelligent agents**:

### Prompt Engineer Agent  
Transforms a basic idea into a highly detailed, cinematic AI art prompt.

### Image Generator Agent  
Uses Google’s **Imagen-4 model** to generate the final image and save it locally.

---

## Architecture

```text
User Input Prompt
       ↓
Prompt Engineer Agent (Gemini 2.5 Flash)
       ↓
Enhanced Cinematic Prompt
       ↓
Image Generator Agent (Imagen-4)
       ↓
output.png Generated

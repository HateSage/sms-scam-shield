# Deployment checklist (not deployed by this change)

1. Render: create a Docker web service from the repository root. Use the existing Dockerfile; set health check `/health` and PORT=8000 if needed. Confirm the provider's current plan and build limits.
2. Vercel: import repository, root directory `frontend`, Next.js preset, set `FASTAPI_BACKEND_URL` to the actual HTTPS backend URL, then deploy.
3. Verify backend `/health`, `/docs`, and POST `/analyze` with `{"text":"Are we meeting today?","include_llm":false}`. Check frontend uses backend rather than its heuristic fallback. Test only synthetic messages.
4. Add actual verified demo URLs to README and CV only after successful checks. Do not publish API keys. Browser local storage is not a secure secret vault; avoid real SMS or sensitive data. Gemini may receive submitted messages when enabled.

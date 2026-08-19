"""Orchestrator Agent — manages the full ArchVault production pipeline."""

from backend.database import get_db
from backend.api.websocket import manager
from .topic_planner import TopicPlannerAgent
from .researcher import ResearcherAgent
from .script_writer import ScriptWriterAgent
from .fact_checker import FactCheckerAgent
from .video_prompt_designer import VideoPromptDesignerAgent
from .voice_audio_agent import VoiceAudioAgent
from .video_editor import VideoEditorAgent
from .youtube_uploader import YouTubeUploaderAgent
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio
import logging

logger = logging.getLogger(__name__)

MAX_FACT_CHECK_RETRIES = 2


class Orchestrator:
    """Manages the end-to-end episode production pipeline.

    Pipeline flow:
        Topic Planning → Research → Script Writing → Fact Checking (loop)
        → [Parallel] Video Prompt Design + Voice/Audio → Video Assembly → Upload
    """

    def __init__(self, db: AsyncSession):
        self.db = db

    async def _broadcast(self, episode_id: int, stage: str, status: str, detail: str = ""):
        """Send a real-time status update to the dashboard via WebSocket."""
        await manager.broadcast({
            "event": "pipeline_update",
            "episode_id": episode_id,
            "stage": stage,
            "status": status,
            "detail": detail,
        })

    async def run_pipeline(self, episode_id: int, topic_hint: str = ""):
        """Execute the full production pipeline for a single episode.

        Args:
            episode_id: Database ID of the episode record.
            topic_hint: Optional keyword/niche to guide topic selection.

        Returns:
            dict with the final video path and YouTube metadata.
        """
        try:
            # ── Stage 1: Topic Planning ──────────────────────────────
            await self._broadcast(episode_id, "topic_planning", "started")
            planner = TopicPlannerAgent()
            topic_brief = await planner.run(
                {"niche": topic_hint or "Architecture & Engineering"}, self.db, episode_id
            )
            await self._broadcast(episode_id, "topic_planning", "completed", topic_brief.get("title", ""))

            # ── Stage 2: Research ────────────────────────────────────
            await self._broadcast(episode_id, "research", "started")
            researcher = ResearcherAgent()
            research_doc = await researcher.run(topic_brief, self.db, episode_id)
            await self._broadcast(episode_id, "research", "completed")

            # ── Stage 3: Script Writing ──────────────────────────────
            await self._broadcast(episode_id, "script_writing", "started")
            writer = ScriptWriterAgent()
            script = await writer.run(research_doc, self.db, episode_id)
            await self._broadcast(episode_id, "script_writing", "completed")

            # ── Stage 4: Fact Checking (with retry loop) ─────────────
            fact_checker = FactCheckerAgent()
            for attempt in range(1, MAX_FACT_CHECK_RETRIES + 1):
                await self._broadcast(episode_id, "fact_checking", "started", f"Attempt {attempt}")
                verification = await fact_checker.run(script, self.db, episode_id)

                pass_rate = verification.get("pass_rate", 0)
                if pass_rate >= 0.95:
                    await self._broadcast(episode_id, "fact_checking", "completed", f"Pass rate: {pass_rate:.0%}")
                    break

                # Revise script with flagged claims
                logger.warning(f"Fact check attempt {attempt} failed ({pass_rate:.0%}). Revising script.")
                await self._broadcast(episode_id, "script_revision", "started")
                script = await writer.run(
                    {**research_doc, "revision_notes": verification.get("failed_claims", [])},
                    self.db, episode_id,
                )
                await self._broadcast(episode_id, "script_revision", "completed")
            else:
                logger.error(f"Episode {episode_id}: fact check failed after {MAX_FACT_CHECK_RETRIES} attempts")
                await self._broadcast(episode_id, "fact_checking", "failed", "Max retries exceeded")

            # ── Stage 5 & 6: Video + Audio (parallel) ────────────────
            await self._broadcast(episode_id, "production", "started", "Video + Audio in parallel")

            video_prompt_designer = VideoPromptDesignerAgent()
            voice_audio = VoiceAudioAgent()

            video_task = asyncio.create_task(
                video_prompt_designer.run(script, self.db, episode_id)
            )
            audio_task = asyncio.create_task(
                voice_audio.run(script, self.db, episode_id)
            )

            video_prompts, audio_output = await asyncio.gather(video_task, audio_task)
            await self._broadcast(episode_id, "production", "completed")

            # ── Stage 7: Video Assembly ──────────────────────────────
            await self._broadcast(episode_id, "assembly", "started")
            editor = VideoEditorAgent()
            final_video = await editor.run(
                {"video_prompts": video_prompts, "audio": audio_output, "script": script},
                self.db, episode_id,
            )
            await self._broadcast(episode_id, "assembly", "completed")

            # ── Stage 8: YouTube Upload ──────────────────────────────
            await self._broadcast(episode_id, "uploading", "started")
            uploader = YouTubeUploaderAgent()
            upload_result = await uploader.run(
                {"video_path": final_video.get("output_path"), "script": script},
                self.db, episode_id,
            )
            await self._broadcast(episode_id, "uploading", "completed", upload_result.get("youtube_url", ""))

            # ── Done ─────────────────────────────────────────────────
            await self._broadcast(episode_id, "pipeline", "completed")
            return {
                "episode_id": episode_id,
                "youtube_url": upload_result.get("youtube_url"),
                "total_cost": sum(
                    a.cost for a in [planner, researcher, writer, fact_checker,
                                     video_prompt_designer, voice_audio, editor, uploader]
                ),
            }

        except Exception as exc:
            logger.exception(f"Pipeline failed for episode {episode_id}")
            await self._broadcast(episode_id, "pipeline", "failed", str(exc))
            raise

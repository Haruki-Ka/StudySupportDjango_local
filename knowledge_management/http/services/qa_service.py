import os
import logging
import re
from typing import List, Dict, Any, Optional
from pathlib import Path

import openai

from knowledge_management.http.services.chroma_service import ChromaDoc, ChromaService

logger = logging.getLogger(__name__)


class QAService:
    """
    RAG のコア処理：
     - chroma で類似ドキュメントを検索
     - コンテキストを組み立て
     - LLM に投げて回答を得る

    小データセット対応:
     - 検索ヒット数が少ない場合は、取得したドキュメント全体をコンテキストに入れる（拡張検索）
     - それでも少ない場合は、質問文のみで回答を生成
    """

    def __init__(
        self,
        chroma: Optional[ChromaService] = None,
        model: str = "gpt-4o",
        distance_threshold: Optional[float] = 0.3,
    ):
        self.chroma = chroma or ChromaService()
        self.model = model
        self.distance_threshold = distance_threshold
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        if self.openai_api_key:
            openai.api_key = self.openai_api_key

        self._prompt_template: str = self._load_prompt_template("rag_prompt.txt")
        self._role: str = self._load_prompt_template("rag_role_prompt.txt")

    def _load_prompt_template(self, file_name) -> str:
        base_dir = Path(__file__).resolve().parent.parent
        prompt_file = base_dir / "prompts" / file_name

        try:
            return prompt_file.read_text(encoding="utf-8")
        except Exception:
            logger.exception(
                "Failed to read prompt template from %s, falling back to default",
                prompt_file,
            )
            # provide sensible defaults per template name
            if file_name == "rag_role_prompt.txt":
                return "You are a helpful assistant. Answer concisely in Japanese and cite sources when used."
            # rag_prompt.txt default
            return (
                "あなたはナレッジベースに基づいて正確に答えるアシスタントです。\n"
                "以下の参考資料（Context）を参考にして、質問に短く端的に回答してください。\n\n"
                "Context:\n{context}\n\nQuestion: {question}\n\nAnswer (日本語):"
            )

    def _build_context(self, docs: List[ChromaDoc]) -> str:
        """
        検索結果から LLM に渡すためのコンテキスト文字列を組み立てる。
        ドキュメント数が少ない場合はその旨を注記する。
        """
        if not docs:
            return ""

        parts = []
        for i, d in enumerate(docs, start=1):
            if isinstance(d, dict):
                md = d.get("metadata", {})
                title = md.get("title", "")
                snippet = d.get("document", "").strip()
                # truncate snippet to avoid overly long prompts
                if len(snippet) > 1000:
                    snippet = snippet[:1000] + " …(truncated)"
                parts.append(f"[{i}] id={d.get('id')} title={title}\n{snippet}\n")
        return "\n---\n".join(parts)

    def _collect_sources(self, docs: List[ChromaDoc]) -> List[Dict[str, Any]]:
        """
        検索結果から sources フィールド用の情報をまとめる。
        同一の post_id が複数チャンクに分かれていても 1 件にまとめる。
        """
        sources: List[Dict[str, Any]] = []
        seen_ids = set()
        for d in docs:
            if not isinstance(d, dict):
                continue
            md = d.get("metadata", {})
            source_id = md.get("post_id") or d.get("id")
            if not source_id or source_id in seen_ids:
                continue
            seen_ids.add(source_id)
            sources.append(
                {
                    "id": source_id,
                    "title": md.get("title") or "",
                    "distance": d.get("distance"),
                }
            )
        return sources

    def _strip_embedded_sources(self, answer: str) -> str:
        """LLM が answer 内に付けた sources 行を取り除く。"""
        lines = []
        for line in answer.splitlines():
            if re.match(r"^\s*sources\s*[:：]", line, flags=re.IGNORECASE):
                continue
            lines.append(line)
        return "\n".join(lines).strip()

    def generate_answer(self, question: str, top_k: int = 5) -> Dict[str, Any]:
        """
        質問を受け取り、RAG による回答を生成して結果を返す。
        戻り値:
          {
            "success": bool,
            "answer": str | None,
            "sources": List[ { id, title, distance } ],
            "context_count": int,
            "error": str | None
          }
        """
        try:
            docs = self.chroma.search(
                question, top_k=top_k, distance_threshold=self.distance_threshold
            )

            # 小データセット対応: ヒット数が少なければ top_k を広げて再検索
            if len(docs) < 2:
                logger.info(
                    "Few docs found (%d). Expanding search to top_k=%d",
                    len(docs),
                    max(10, top_k),
                )
                docs = self.chroma.search(
                    question,
                    top_k=max(10, top_k),
                    distance_threshold=self.distance_threshold,
                )

            logging.info(
                "RAG context docs count=%d (threshold=%s)",
                len(docs),
                self.distance_threshold,
            )

            context = self._build_context(docs)
            logging.info("RAG context built:\n%s", context)
            prompt = self._prompt_template.format(
                context=context or "(no context found)", question=question
            )
            logging.info("RAG   prompt:\n%s", prompt)

            if not self.openai_api_key:
                logger.error("OPENAI_API_KEY is not set")
                return {
                    "success": False,
                    "answer": None,
                    "error": "LLM の API キーが未設定です。",
                    "sources": [],
                    "context_count": len(docs),
                }

            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self._role},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.0,
                max_tokens=800,
            )

            answer = response["choices"][0]["message"]["content"].strip()
            answer = self._strip_embedded_sources(answer)
            sources = self._collect_sources(docs)

            return {
                "success": True,
                "answer": answer,
                "sources": sources,
                "context_count": len(docs),
                "error": None,
            }
        except Exception:
            logger.exception("Failed to generate RAG answer")
            return {
                "success": False,
                "answer": None,
                "error": "回答生成中にエラーが発生しました。",
                "sources": [],
                "context_count": 0,
            }

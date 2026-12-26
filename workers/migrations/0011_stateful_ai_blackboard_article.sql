-- Idempotent public article registration for the GitHub Pages stateful AI & blackboard swarms guide.
-- INSERT OR IGNORE only; preserves existing articles and draft/admin content.
INSERT OR IGNORE INTO articles
(slug,title,summary,category,url,is_published,published_at,body_md,content_type,seo_title,seo_description,cover_url,content_override,published_snapshot)
VALUES (
'stateful-ai-agents-blackboard-memory-explained',
'Why Long-Context AI Agents Forget — And How Stateful Blackboard Swarms Fix It | Nawaz Sharif',
'Illustrated systems deep dive comparing long-context prompts, RAG, stateless agents and stateful blackboard swarms—with token maths, Harvey LAB data and an audit of 6,428 real entries.',
'Agentic AI / Systems Architecture / Benchmarks',
'/stateful-ai-agents-blackboard-memory-explained.html',
1,
'2026-12-26 00:00:00',
'',
'legacy',
'Why Long-Context AI Agents Forget — And How Stateful Blackboard Swarms Fix It',
'Illustrated systems deep dive comparing long-context prompts, RAG, stateless agents and stateful blackboard swarms—with token maths, Harvey LAB data and an audit of 6,428 real entries.',
'',0,''
);

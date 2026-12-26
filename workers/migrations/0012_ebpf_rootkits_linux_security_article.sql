-- Idempotent public article registration for the GitHub Pages eBPF rootkits defensive Linux guide.
-- INSERT OR IGNORE only; preserves existing articles and draft/admin content.
INSERT OR IGNORE INTO articles
(slug,title,summary,category,url,is_published,published_at,body_md,content_type,seo_title,seo_description,cover_url,content_override,published_snapshot)
VALUES (
'ebpf-rootkits-linux-detection-bpftool-guide',
'eBPF Rootkits on Linux: Why ps, ss and ls Can Lie — And How Defenders Catch Them | Nawaz Sharif',
'Defensive Linux kernel security guide explaining Netlink length inflation, -ENOENT truncation, BPF_PROG_LOAD load-time fingerprinting, safe bpftool checks and four-layer hardening.',
'Linux Security / Kernel / Detection Engineering',
'/ebpf-rootkits-linux-detection-bpftool-guide.html',
1,
'2026-12-26 00:00:00',
'',
'legacy',
'eBPF Rootkits on Linux: Why ps, ss and ls Can Lie — And How Defenders Catch Them',
'Defensive Linux kernel security guide explaining Netlink length inflation, -ENOENT truncation, BPF_PROG_LOAD load-time fingerprinting, safe bpftool checks and four-layer hardening.',
'',0,''
);

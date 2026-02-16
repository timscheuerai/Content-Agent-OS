#!/usr/bin/env python3
"""
Unipile LinkedIn Analytics — fetch and manage LinkedIn content.

Usage:
  python3 scripts/unipile_analytics.py my-posts [--limit 20] [--sort-by impressions]
  python3 scripts/unipile_analytics.py post-detail <post_id>
  python3 scripts/unipile_analytics.py post-comments <post_id>
  python3 scripts/unipile_analytics.py publish --text "Post content"
  python3 scripts/unipile_analytics.py reply-comment --post-id <id> --text "Reply"
  python3 scripts/unipile_analytics.py competitor-posts <profile_id> [--limit 20]
  python3 scripts/unipile_analytics.py followers [--limit 50]
"""

import argparse
import os
import sys
from pathlib import Path

import requests


def load_env():
    """Load credentials from env vars, falling back to .env file."""
    keys = ["UNIPILE_API_KEY", "UNIPILE_BASE_URL", "UNIPILE_ACCOUNT_ID", "UNIPILE_LINKEDIN_ID"]
    env = {k: os.environ.get(k) for k in keys}

    # Fall back to .env file if any are missing
    if not all(env.values()):
        env_path = Path(__file__).resolve().parent.parent / ".env"
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k, v = k.strip(), v.strip().strip('"').strip("'")
                if k in keys and not env.get(k):
                    env[k] = v

    missing = [k for k in keys if not env.get(k)]
    if missing:
        print(f"Error: Missing credentials: {', '.join(missing)}", file=sys.stderr)
        print("Set them in environment or in .env file.", file=sys.stderr)
        sys.exit(1)

    return env


def api_get(env, path, params=None):
    """Make a GET request to the Unipile API."""
    url = f"{env['UNIPILE_BASE_URL']}/api/v1{path}"
    headers = {"X-API-KEY": env["UNIPILE_API_KEY"]}
    p = {"account_id": env["UNIPILE_ACCOUNT_ID"]}
    if params:
        p.update(params)

    resp = requests.get(url, headers=headers, params=p, timeout=30)
    if resp.status_code != 200:
        print(f"Error: API returned {resp.status_code}", file=sys.stderr)
        print(resp.text[:500], file=sys.stderr)
        sys.exit(1)
    return resp.json()


def api_post(env, path, body=None):
    """Make a POST request to the Unipile API."""
    url = f"{env['UNIPILE_BASE_URL']}/api/v1{path}"
    headers = {"X-API-KEY": env["UNIPILE_API_KEY"], "Content-Type": "application/json"}
    payload = {"account_id": env["UNIPILE_ACCOUNT_ID"]}
    if body:
        payload.update(body)

    resp = requests.post(url, headers=headers, json=payload, timeout=30)
    if resp.status_code not in (200, 201):
        print(f"Error: API returned {resp.status_code}", file=sys.stderr)
        print(resp.text[:500], file=sys.stderr)
        sys.exit(1)
    return resp.json()


def cmd_my_posts(env, args):
    """List own posts with analytics."""
    params = {}
    if args.limit:
        params["limit"] = str(args.limit)

    linkedin_id = env.get("UNIPILE_LINKEDIN_ID") or env["UNIPILE_ACCOUNT_ID"]
    data = api_get(env, f"/users/{linkedin_id}/posts", params)
    items = data.get("items", data) if isinstance(data, dict) else data

    if not items:
        print("No posts found.")
        return

    # Normalize to list
    posts = items if isinstance(items, list) else [items]

    # Sort
    sort_key = {
        "impressions": "impressions_counter",
        "reactions": "reaction_counter",
        "comments": "comment_counter",
        "reposts": "repost_counter",
    }.get(args.sort_by, "impressions_counter")

    posts.sort(key=lambda p: p.get(sort_key, 0), reverse=True)

    # Output markdown table
    print("# My LinkedIn Posts — Performance\n")
    print(f"| # | Date | Impressions | Reactions | Comments | Reposts | Text (preview) |")
    print(f"|---|------|-------------|-----------|----------|---------|----------------|")

    for i, post in enumerate(posts, 1):
        text = (post.get("text") or "").replace("\n", " ").replace("|", "/")
        preview = text[:80] + "..." if len(text) > 80 else text
        date = post.get("parsed_datetime", post.get("date", "—"))
        if isinstance(date, str) and "T" in date:
            date = date.split("T")[0]

        imp = post.get("impressions_counter", 0)
        react = post.get("reaction_counter", 0)
        comm = post.get("comment_counter", 0)
        repost = post.get("repost_counter", 0)

        print(f"| {i} | {date} | {imp} | {react} | {comm} | {repost} | {preview} |")

    # Print post IDs for follow-up
    print(f"\n**Total posts**: {len(posts)}")
    print(f"\n### Post IDs (for deep-dive)\n")
    for i, post in enumerate(posts[:10], 1):
        pid = post.get("id", post.get("social_id", "unknown"))
        text = (post.get("text") or "")[:50].replace("\n", " ")
        print(f"- `{pid}` — {text}...")


def cmd_post_detail(env, args):
    """Get full details of a specific post."""
    data = api_get(env, f"/posts/{args.post_id}")

    print(f"# Post Detail\n")
    print(f"**ID**: {data.get('id', data.get('social_id', '—'))}")
    print(f"**Date**: {data.get('parsed_datetime', data.get('date', '—'))}")
    print(f"**URL**: {data.get('share_url', '—')}")
    print()

    print("## Metrics\n")
    print(f"| Metric | Count |")
    print(f"|--------|-------|")
    print(f"| Impressions | {data.get('impressions_counter', 0)} |")
    print(f"| Reactions | {data.get('reaction_counter', 0)} |")
    print(f"| Comments | {data.get('comment_counter', 0)} |")
    print(f"| Reposts | {data.get('repost_counter', 0)} |")
    print()

    print("## Full Text\n")
    print(data.get("text", "(no text)"))
    print()

    author = data.get("author", {})
    if author:
        print(f"## Author\n")
        print(f"**Name**: {author.get('name', '—')}")
        print(f"**Headline**: {author.get('headline', '—')}")

    attachments = data.get("attachments", [])
    if attachments:
        print(f"\n## Attachments\n")
        for att in attachments:
            print(f"- {att.get('type', 'unknown')}: {att.get('url', '—')}")


def cmd_post_comments(env, args):
    """List comments on a post."""
    data = api_get(env, f"/posts/{args.post_id}/comments")
    items = data.get("items", data) if isinstance(data, dict) else data

    if not items:
        print("No comments found.")
        return

    comments = items if isinstance(items, list) else [items]

    print(f"# Comments on Post {args.post_id}\n")
    print(f"**Total**: {len(comments)}\n")

    for i, c in enumerate(comments, 1):
        author = c.get("author", {})
        name = author.get("name", "Unknown")
        text = (c.get("text") or "").strip()
        print(f"### {i}. {name}\n")
        print(f"{text}\n")


def cmd_publish(env, args):
    """Publish a LinkedIn post."""
    data = api_post(env, "/posts", {"text": args.text})

    post_id = data.get("post_id", data.get("id", "unknown"))
    print(f"# Post Published\n")
    print(f"**Post ID**: `{post_id}`")
    print(f"**Status**: Published successfully")
    print(f"\nCheck performance in 24-48 hours with:")
    print(f"```\npython3 scripts/unipile_analytics.py post-detail {post_id}\n```")


def cmd_reply_comment(env, args):
    """Reply to a comment on a post."""
    body = {"text": args.text}
    if args.comment_id:
        body["comment_id"] = args.comment_id

    data = api_post(env, f"/posts/{args.post_id}/comments", body)
    print(f"# Comment Posted\n")
    print(f"**On post**: `{args.post_id}`")
    print(f"**Text**: {args.text}")
    print(f"**Status**: {data.get('object', 'Sent')}")


def cmd_competitor_posts(env, args):
    """Pull another user's posts with metrics."""
    params = {}
    if args.limit:
        params["limit"] = str(args.limit)

    data = api_get(env, f"/users/{args.profile_id}/posts", params)
    items = data.get("items", data) if isinstance(data, dict) else data

    if not items:
        print("No posts found for this profile.")
        return

    posts = items if isinstance(items, list) else [items]

    # Sort by impressions
    posts.sort(key=lambda p: p.get("impressions_counter", 0) + p.get("reaction_counter", 0), reverse=True)

    author_name = "Unknown"
    if posts and posts[0].get("author", {}).get("name"):
        author_name = posts[0]["author"]["name"]

    print(f"# Posts by {author_name}\n")
    print(f"| # | Date | Impressions | Reactions | Comments | Reposts | Text (preview) |")
    print(f"|---|------|-------------|-----------|----------|---------|----------------|")

    for i, post in enumerate(posts, 1):
        text = (post.get("text") or "").replace("\n", " ").replace("|", "/")
        preview = text[:80] + "..." if len(text) > 80 else text
        date = post.get("parsed_datetime", post.get("date", "—"))
        if isinstance(date, str) and "T" in date:
            date = date.split("T")[0]

        imp = post.get("impressions_counter", 0)
        react = post.get("reaction_counter", 0)
        comm = post.get("comment_counter", 0)
        repost = post.get("repost_counter", 0)

        print(f"| {i} | {date} | {imp} | {react} | {comm} | {repost} | {preview} |")

    print(f"\n**Total posts**: {len(posts)}")

    # Print post IDs for follow-up
    print(f"\n### Post IDs (for deep-dive)\n")
    for i, post in enumerate(posts[:10], 1):
        pid = post.get("id", post.get("social_id", "unknown"))
        text = (post.get("text") or "")[:50].replace("\n", " ")
        print(f"- `{pid}` — {text}...")


def cmd_followers(env, args):
    """List followers for audience analysis."""
    params = {}
    if args.limit:
        params["limit"] = str(args.limit)

    linkedin_id = env.get("UNIPILE_LINKEDIN_ID") or env["UNIPILE_ACCOUNT_ID"]
    data = api_get(env, f"/users/{linkedin_id}/relations", params)
    items = data.get("items", data) if isinstance(data, dict) else data

    if not items:
        print("No followers found.")
        return

    followers = items if isinstance(items, list) else [items]

    print(f"# Your LinkedIn Network\n")
    print(f"| # | Name | Headline | Profile ID |")
    print(f"|---|------|----------|------------|")

    for i, f in enumerate(followers, 1):
        name = f.get("name", "Unknown")
        headline = (f.get("headline") or "—").replace("\n", " ").replace("|", "/")
        if len(headline) > 60:
            headline = headline[:57] + "..."
        pid = f.get("public_identifier", f.get("id", "—"))
        print(f"| {i} | {name} | {headline} | {pid} |")

    print(f"\n**Total**: {len(followers)}")


def main():
    parser = argparse.ArgumentParser(description="Unipile LinkedIn Analytics")
    sub = parser.add_subparsers(dest="command", required=True)

    # my-posts
    p_posts = sub.add_parser("my-posts", help="List own posts with analytics")
    p_posts.add_argument("--limit", type=int, default=20)
    p_posts.add_argument(
        "--sort-by",
        choices=["impressions", "reactions", "comments", "reposts"],
        default="impressions",
    )

    # post-detail
    p_detail = sub.add_parser("post-detail", help="Get full post details")
    p_detail.add_argument("post_id", help="Post ID or social_id")

    # post-comments
    p_comments = sub.add_parser("post-comments", help="List post comments")
    p_comments.add_argument("post_id", help="Post ID or social_id")

    # publish
    p_publish = sub.add_parser("publish", help="Publish a LinkedIn post")
    p_publish.add_argument("--text", required=True, help="Post text content")

    # reply-comment
    p_reply = sub.add_parser("reply-comment", help="Reply to a comment")
    p_reply.add_argument("--post-id", required=True, help="Post ID to comment on")
    p_reply.add_argument("--text", required=True, help="Comment text")
    p_reply.add_argument("--comment-id", default=None, help="Reply to specific comment (thread)")

    # competitor-posts
    p_comp = sub.add_parser("competitor-posts", help="Pull another user's posts")
    p_comp.add_argument("profile_id", help="LinkedIn profile ID or public identifier")
    p_comp.add_argument("--limit", type=int, default=20)

    # followers
    p_follow = sub.add_parser("followers", help="List your network/connections")
    p_follow.add_argument("--limit", type=int, default=50)

    args = parser.parse_args()
    env = load_env()

    commands = {
        "my-posts": cmd_my_posts,
        "post-detail": cmd_post_detail,
        "post-comments": cmd_post_comments,
        "publish": cmd_publish,
        "reply-comment": cmd_reply_comment,
        "competitor-posts": cmd_competitor_posts,
        "followers": cmd_followers,
    }
    commands[args.command](env, args)


if __name__ == "__main__":
    main()

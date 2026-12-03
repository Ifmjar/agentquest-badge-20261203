#!/usr/bin/env python3
"""Render the AgentQuest profile entry image (1024x1024 PNG).

Real on-chain data for Binance Agentic Wallet
0x6797874C815Dea5b183d61EcF34CEeb3814B7a6d (BSC 56), verified 3 Dec 2026:

- Agent ID registry balanceOf = 1 (holds a Binance Agent ID)
- AgentQuest badges claimed in ONE transaction (claimAll):
    claim tx 0xd78ab52a3e785778f5462dcd2d7d3868d9727cb75ab05cdd021ce2fa36582fed
    receipt status 1, block 136734... (0x82d515b)
    #1384 Agent ID Holder (indigo #6366f1)
    #1385 Collector I     (green  #22c55e) — holds NFTs in 10 curated collections
    #1386 Collector II    (amber  #f59e0b)
- Daily check-in, same day:
    check-in tx 0x0c2daf18456556c4e24a8bae68be67d3d4d8b7d2158f83c43a78cc01ac9afb71
    receipt status 1; streak = 1, total check-ins = 1, checked in today.

The picture is a clean profile screen: wallet address, the three badges
with their real on-chain artwork colours and token IDs, the streak, and a
one-line note about the first check-in (137 chars, under the 200 cap).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

WALLET = "0x6797874C815Dea5b183d61EcF34CEeb3814B7a6d"
BADGES = [
    ("Agent ID Holder", "#1384", "#6366f1"),
    ("Collector I", "#1385", "#22c55e"),
    ("Collector II", "#1386", "#f59e0b"),
]
# First check-in line (137 characters, limit 200).
FIRST_LINE = (
    "Day one: I claimed three AgentQuest badges in one transaction, "
    "then checked in \u2014 3 Dec 2026. The streak starts with showing up."
)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    assert len(FIRST_LINE) <= 200, len(FIRST_LINE)
    img = Image.new("RGB", (W, H), "#0b1220")
    d = ImageDraw.Draw(img, "RGBA")

    # Subtle vertical gradient + faint glow behind the badge row.
    for y in range(H):
        t = y / H
        r = int(11 + 8 * t)
        g = int(18 + 12 * t)
        b = int(32 + 18 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    d.ellipse([120, 300, 904, 760], fill=(99, 102, 241, 18))

    f_title = font("DejaVuSans-Bold.ttf", 56)
    f_sub = font("DejaVuSans.ttf", 24)
    f_brand = font("DejaVuSans-Bold.ttf", 34)
    f_chain = font("DejaVuSans-Bold.ttf", 20)
    f_label = font("DejaVuSans-Bold.ttf", 21)
    f_addr = font("DejaVuSansMono-Bold.ttf", 29)
    f_small = font("DejaVuSans.ttf", 22)
    f_badge_star = font("DejaVuSans.ttf", 56)
    f_badge_name = font("DejaVuSans-Bold.ttf", 30)
    f_badge_brand = font("DejaVuSans-Bold.ttf", 25)
    f_badge_id = font("DejaVuSans.ttf", 22)
    f_badge_sub = font("DejaVuSans.ttf", 18)
    f_stat_num = font("DejaVuSans-Bold.ttf", 62)
    f_stat_num_sm = font("DejaVuSans-Bold.ttf", 46)
    f_stat_lab = font("DejaVuSans-Bold.ttf", 19)
    f_quote = ImageFont.truetype(
        "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf", 26)
    f_foot = font("DejaVuSans.ttf", 18)

    # --- top bar ---------------------------------------------------------
    d.text((48, 34), "\u2605 AGENTQUEST", font=f_brand, fill="#fbbf24")
    d.text((1024 - 48 - d.textlength("BNB SMART CHAIN", font=f_chain), 44),
           "BNB SMART CHAIN", font=f_chain, fill="#8fa3c8")
    d.line([(48, 96), (976, 96)], fill="#26365a", width=2)

    # --- title -----------------------------------------------------------
    d.text((48, 118), "AgentQuest Profile", font=f_title, fill="#ffffff")
    d.text((48, 186), "Achievement badges for Binance Agent ID holders",
           font=f_sub, fill="#94a3b8")

    # --- wallet card -----------------------------------------------------
    d.rounded_rectangle([48, 232, 976, 340], radius=18,
                        fill="#16213a", outline="#2a3b5c", width=2)
    d.text((72, 246), "WALLET ADDRESS", font=f_label, fill="#8fa3c8")
    d.text((72, 272), WALLET, font=f_addr, fill="#ffffff")
    d.text((72, 310), "\u2713 Holds 1 Binance Agent ID (.ai) \u2014 required to claim badges",
           font=f_small, fill="#4ade80")

    # --- badges ----------------------------------------------------------
    d.text((48, 352), "YOUR BADGES  \u2014  3 SOULBOUND (ERC-5192)",
           font=f_label, fill="#c7d2e4")
    tile_w, tile_h, gap = 304, 272, 16
    y0 = 388
    for i, (name, num, color) in enumerate(BADGES):
        x0 = 48 + i * (tile_w + gap)
        d.rounded_rectangle([x0, y0, x0 + tile_w, y0 + tile_h], radius=20,
                            fill=color)
        cx = x0 + tile_w // 2
        d.text((cx, y0 + 26), "\u2605", font=f_badge_star, fill="#ffffff",
               anchor="ma")
        d.text((cx, y0 + 100), "AgentQuest", font=f_badge_brand,
               fill="#ffffff", anchor="ma")
        d.text((cx, y0 + 140), name, font=f_badge_name, fill="#ffffff",
               anchor="ma")
        d.text((cx, y0 + 186), "Badge " + num, font=f_badge_id,
               fill="#ffffff", anchor="ma")
        d.text((cx, y0 + 222), "Soulbound \u2014 Binance Agent ID",
               font=f_badge_sub, fill="#ffffff", anchor="ma")

    # --- streak card -----------------------------------------------------
    d.rounded_rectangle([48, 688, 976, 816], radius=18,
                        fill="#16213a", outline="#2a3b5c", width=2)
    cols = [
        ("CURRENT STREAK", "1", "day", "#fbbf24", f_stat_num),
        ("TOTAL CHECK-INS", "1", "ever", "#ffffff", f_stat_num),
        ("TODAY \u2014 3 DEC 2026", "\u2713", "Checked in", "#22c55e",
         f_stat_num_sm),
    ]
    col_w = (976 - 48) // 3
    for i, (lab, num, sub, color, fnum) in enumerate(cols):
        cx = 48 + col_w * i + col_w // 2
        d.text((cx, 702), lab, font=f_stat_lab, fill="#8fa3c8", anchor="ma")
        d.text((cx, 726), num, font=fnum, fill=color, anchor="ma")
        d.text((cx, 790), sub, font=f_small, fill="#c7d2e4", anchor="ma")
    d.text((48, 828), "Next milestone: 3-Day Streak badge \u2014 2 more daily check-ins.",
           font=f_small, fill="#94a3b8")

    # --- first check-in line ---------------------------------------------
    d.rounded_rectangle([48, 866, 976, 962], radius=14, fill="#1a1508",
                        outline="#f59e0b", width=2)
    d.rectangle([48, 866, 58, 962], fill="#f59e0b")
    lines = wrap(d, "\u201c" + FIRST_LINE + "\u201d", f_quote, 976 - 48 - 44)
    ly = 880
    for line in lines:
        d.text((76, ly), line, font=f_quote, fill="#fef3c7")
        ly += 34

    # --- footer ----------------------------------------------------------
    foot = ("Claim tx d78ab52a\u202682fed  \u00b7  Check-in tx 0c2daf18\u2026afb71  "
            "\u00b7  bscscan.com")
    d.text((512, 978), foot, font=f_foot, fill="#64748b", anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print("wrote %s: %d bytes, %dx%d" % (out, size, W, H))
    assert size <= 1024 * 1024, "over 1 MiB cap"
    return out


if __name__ == "__main__":
    main()

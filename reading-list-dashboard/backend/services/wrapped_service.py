import io
import json
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from sqlalchemy.orm import Session
from services.reading_analytics_service import get_reading_overview, get_monthly_stats
from services.diversity_service import get_diversity_metrics
from services.speed_service import get_speed_metrics
from services.goal_service import get_goal_with_projection


PRIMARY = HexColor("#8B4513")
ACCENT = HexColor("#F59E0B")
DARK = HexColor("#1E293B")
BG = HexColor("#FEFCE8")


def generate_wrapped_pdf(db: Session, user_id: int, year: int, narrative: str = "") -> io.BytesIO:
    overview = get_reading_overview(db, user_id)
    diversity = get_diversity_metrics(db, user_id)
    speed = get_speed_metrics(db, user_id)
    goal = get_goal_with_projection(db, user_id, year)

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5 * inch, bottomMargin=0.5 * inch)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("WrappedTitle", parent=styles["Title"], fontSize=28, textColor=PRIMARY,
                                  alignment=TA_CENTER, spaceAfter=20, fontName="Helvetica-Bold")
    subtitle_style = ParagraphStyle("WrappedSubtitle", parent=styles["Heading2"], fontSize=16, textColor=DARK,
                                     alignment=TA_CENTER, spaceAfter=12)
    stat_style = ParagraphStyle("StatStyle", parent=styles["Normal"], fontSize=14, textColor=DARK,
                                 alignment=TA_CENTER, spaceAfter=8)
    body_style = ParagraphStyle("BodyStyle", parent=styles["Normal"], fontSize=11, textColor=DARK,
                                 alignment=TA_LEFT, spaceAfter=6, leading=16)
    section_style = ParagraphStyle("SectionStyle", parent=styles["Heading3"], fontSize=14, textColor=PRIMARY,
                                    spaceAfter=8, spaceBefore=16)

    elements = []

    # Title
    elements.append(Paragraph(f"📖 Your {year} Reading Wrapped", title_style))
    elements.append(Spacer(1, 10))

    # Big stats
    stats_data = [
        ["📚 Books Read", str(overview["finished"])],
        ["📄 Pages Read", f"{overview['total_pages_read']:,}"],
        ["⭐ Average Rating", str(overview["avg_rating"])],
        ["🔥 Streak", f"{overview['current_streak_weeks']} weeks"],
        ["🎯 Goal Progress", f"{goal['books_completed']}/{goal['target_books']}"],
    ]

    stats_table = Table(stats_data, colWidths=[3 * inch, 2 * inch])
    stats_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG),
        ("TEXTCOLOR", (0, 0), (0, -1), PRIMARY),
        ("TEXTCOLOR", (1, 0), (1, -1), DARK),
        ("FONTSIZE", (0, 0), (-1, -1), 14),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
    ]))
    elements.append(stats_table)
    elements.append(Spacer(1, 20))

    # Genre Diversity
    elements.append(Paragraph("Genre Diversity", section_style))
    genre_dist = diversity.get("genre_distribution", {})
    if genre_dist:
        genre_data = [["Genre", "Books Read"]]
        for genre, count in sorted(genre_dist.items(), key=lambda x: x[1], reverse=True):
            genre_data.append([genre, str(count)])
        genre_table = Table(genre_data, colWidths=[3.5 * inch, 1.5 * inch])
        genre_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), PRIMARY),
            ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BACKGROUND", (0, 1), (-1, -1), BG),
            ("ALIGN", (1, 0), (1, -1), "CENTER"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#D4A574")),
        ]))
        elements.append(genre_table)
    elements.append(Spacer(1, 12))

    # Speed highlights
    elements.append(Paragraph("Reading Speed", section_style))
    fastest = speed.get("fastest_book")
    slowest = speed.get("slowest_book")
    if fastest:
        elements.append(Paragraph(f"🚀 Fastest: <b>{fastest['title']}</b> — {fastest['pages_per_day']} pages/day", body_style))
    if slowest:
        elements.append(Paragraph(f"🐢 Slowest: <b>{slowest['title']}</b> — {slowest['pages_per_day']} pages/day", body_style))
    elements.append(Paragraph(f"📈 Speed trend: {speed.get('speed_trend', 'stable')}", body_style))
    elements.append(Spacer(1, 12))

    # Narrative
    if narrative:
        elements.append(Paragraph("Your Year in Words", section_style))
        for paragraph in narrative.split("\n\n"):
            if paragraph.strip():
                elements.append(Paragraph(paragraph.strip(), body_style))
        elements.append(Spacer(1, 12))

    # Footer
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Generated by Reading List Dashboard ✨", ParagraphStyle(
        "Footer", parent=styles["Normal"], fontSize=9, textColor=HexColor("#9CA3AF"), alignment=TA_CENTER
    )))

    doc.build(elements)
    buffer.seek(0)
    return buffer

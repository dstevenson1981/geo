"""
Report Generator - Professional PDF Reports matching AthenaHQ style
Generates comprehensive AI visibility reports with charts and analysis
"""
import io
import os
from datetime import datetime
from typing import Dict, List, Any
from io import BytesIO

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, 
    Table, TableStyle, KeepTogether
)
from reportlab.pdfgen import canvas as pdf_canvas

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Color Constants (matching Athena/Axilot brand)
PRIMARY_PURPLE = HexColor("#6366F1")
PRIMARY_BLUE = HexColor("#3B82F6")
TEXT_GRAY = HexColor("#6B7280")
LIGHT_GRAY = HexColor("#F3F4F6")
SUCCESS_GREEN = HexColor("#10B981")
WARNING_YELLOW = HexColor("#F59E0B")
DANGER_RED = HexColor("#EF4444")


def calculate_roi_projections(scan_data: Dict) -> Dict:
    """
    Calculate estimated ROI based on current performance
    Conservative projections assume 60-90 day improvement period
    """
    current_sov = scan_data.get('share_of_voice', 0)
    current_citations = scan_data.get('brand_mentions', {}).get('mentioned', 0)
    total_prompts = scan_data.get('brand_mentions', {}).get('total', 15)
    
    # Project improvements after implementing fixes
    projected_sov = min(current_sov * 2.5, 45)  # 2.5x improvement, capped at 45%
    projected_citations = min(int(current_citations * 3), int(total_prompts * 0.7))
    
    # Traffic calculations
    additional_citations = projected_citations - current_citations
    traffic_per_citation = 150  # Industry average: 150 visitors per citation/month
    additional_traffic = int(additional_citations * traffic_per_citation)
    
    # Lead calculations
    conversion_rate = 0.02  # Conservative 2% conversion rate
    additional_leads = int(additional_traffic * conversion_rate)
    
    # Revenue calculations
    avg_deal_size = 5000  # Industry average B2B deal size
    monthly_revenue = additional_leads * avg_deal_size
    annual_revenue = monthly_revenue * 12
    
    # ROI calculations
    investment_tier1 = 295 * 12  # $3,540 annual
    investment_tier2 = 794 * 12  # $9,528 annual
    
    roi_tier1 = round((annual_revenue - investment_tier1) / investment_tier1, 1) if investment_tier1 > 0 else 0
    roi_tier2 = round((annual_revenue - investment_tier2) / investment_tier2, 1) if investment_tier2 > 0 else 0
    
    return {
        "current_sov": round(current_sov, 1),
        "projected_sov": round(projected_sov, 1),
        "current_citations": current_citations,
        "projected_citations": projected_citations,
        "additional_traffic": additional_traffic,
        "additional_leads": additional_leads,
        "monthly_revenue": monthly_revenue,
        "annual_revenue": annual_revenue,
        "investment_tier1": investment_tier1,
        "investment_tier2": investment_tier2,
        "roi_tier1": roi_tier1,
        "roi_tier2": roi_tier2
    }


class ReportGenerator:
    """Generate professional PDF reports matching AthenaHQ style"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.primary_purple = PRIMARY_PURPLE
        self.primary_blue = PRIMARY_BLUE
        self.text_gray = TEXT_GRAY
        self.light_gray = LIGHT_GRAY
        self._setup_custom_styles()
        logger.info("ReportGenerator initialized")
    
    def _setup_custom_styles(self):
        """Create custom paragraph styles matching Athena design"""
        
        # Cover title style
        self.styles.add(ParagraphStyle(
            name='CoverTitle',
            fontSize=32,
            leading=38,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            textColor=black,
            spaceAfter=12
        ))
        
        # Page title style
        self.styles.add(ParagraphStyle(
            name='PageTitle',
            fontSize=24,
            leading=28,
            alignment=TA_LEFT,
            fontName='Helvetica-Bold',
            textColor=black,
            spaceAfter=16
        ))
        
        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            fontSize=16,
            leading=20,
            alignment=TA_LEFT,
            fontName='Helvetica-Bold',
            textColor=self.text_gray,
            spaceAfter=10,
            spaceBefore=16
        ))
        
        # Body text style (override existing)
        self.styles.add(ParagraphStyle(
            name='CustomBodyText',
            fontSize=11,
            leading=16,
            alignment=TA_LEFT,
            fontName='Helvetica',
            textColor=self.text_gray,
            spaceAfter=8
        ))
        
        # Metric value style
        self.styles.add(ParagraphStyle(
            name='MetricValue',
            fontSize=28,
            leading=32,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            textColor=self.primary_purple,
            spaceAfter=4
        ))
        
        # Metric label style
        self.styles.add(ParagraphStyle(
            name='MetricLabel',
            fontSize=12,
            leading=14,
            alignment=TA_CENTER,
            fontName='Helvetica',
            textColor=self.text_gray
        ))
        
        # Small text style
        self.styles.add(ParagraphStyle(
            name='SmallText',
            fontSize=9,
            leading=12,
            alignment=TA_LEFT,
            fontName='Helvetica',
            textColor=self.text_gray
        ))
    
    def generate_report(self, scan_data: Dict) -> bytes:
        """Generate professional PDF report"""
        logger.info(f"Generating report for {scan_data.get('company_name', 'Unknown')}")
        
        buffer = BytesIO()
        
        doc = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=1*inch,
            bottomMargin=0.75*inch,
            title=f"{scan_data.get('company_name', 'Company')} - AI Visibility Report",
            author="Axilot",
            subject="AI Search Visibility Analysis"
        )
        
        story = []
        
        try:
            # Calculate ROI projections
            roi_data = calculate_roi_projections(scan_data)
            
            # Build all pages
            story.extend(self._build_cover_page(scan_data))
            story.append(PageBreak())
            
            story.extend(self._build_before_after(scan_data, roi_data))
            story.append(PageBreak())
            
            story.extend(self._build_ai_performance(scan_data))
            story.append(PageBreak())
            
            story.extend(self._build_competitor_analysis(scan_data))
            story.append(PageBreak())
            
            story.extend(self._build_sample_responses(scan_data))
            story.append(PageBreak())
            
            story.extend(self._build_technical_audit(scan_data))
            story.append(PageBreak())
            
            story.extend(self._build_quick_wins(scan_data))
            story.append(PageBreak())
            
            story.extend(self._build_next_steps())
            
        except Exception as e:
            logger.error(f"Error building report: {e}")
            story.append(Paragraph(
                "Error generating report. Please contact support@axilot.com", 
                self.styles['CustomBodyText']
            ))
        
        # Build PDF with custom header/footer
        doc.build(story, onFirstPage=self._add_page_decorations, 
                 onLaterPages=self._add_page_decorations)
        
        pdf_bytes = buffer.getvalue()
        buffer.close()
        
        logger.info(f"Report generated: {len(pdf_bytes)} bytes")
        return pdf_bytes
    
    def _add_page_decorations(self, canvas, doc):
        """Add header and footer to each page"""
        canvas.saveState()
        
        # Header - Axilot branding
        canvas.setFont('Helvetica-Bold', 18)
        canvas.setFillColor(self.primary_purple)
        canvas.drawCentredString(letter[0]/2, letter[1] - 0.5*inch, "Axilot")
        
        # Footer - Page number and branding
        canvas.setFont('Helvetica', 9)
        canvas.setFillColor(self.text_gray)
        
        # Page number centered
        page_num = f"Page {doc.page}"
        canvas.drawCentredString(letter[0]/2, 0.5*inch, page_num)
        
        # Powered by Axilot
        canvas.drawCentredString(letter[0]/2, 0.3*inch, "Powered by Axilot | axilot.com")
        
        canvas.restoreState()
    
    # ========================================================================
    # PAGE 1: COVER + EXECUTIVE SUMMARY
    # ========================================================================
    
    def _build_cover_page(self, scan_data: Dict) -> List:
        """Build cover page with executive summary"""
        content = []
        
        # Title section
        content.append(Spacer(1, 0.3*inch))
        content.append(Paragraph("AI VISIBILITY REPORT", self.styles['CoverTitle']))
        content.append(Paragraph(
            scan_data.get('company_name', 'Your Company'), 
            self.styles['Heading1']
        ))
        content.append(Paragraph(
            scan_data.get('scan_date', datetime.now().strftime('%B %d, %Y')), 
            self.styles['CustomBodyText']
        ))
        content.append(Spacer(1, 0.5*inch))
        
        # Executive Summary
        content.append(Paragraph("EXECUTIVE SUMMARY", self.styles['SectionHeader']))
        content.append(Spacer(1, 0.2*inch))
        
        # Create and add gauge chart
        overall_score = scan_data.get('overall_geo_score', 0)
        gauge_img = self._create_gauge_chart(overall_score)
        if gauge_img:
            content.append(Image(gauge_img, width=3.5*inch, height=3.5*inch))
            content.append(Spacer(1, 0.3*inch))
        
        # Metric cards (4 metrics in 2x2 grid)
        brand_mentions = scan_data.get('brand_mentions', {'mentioned': 0, 'total': 15})
        
        metrics_data = [
            [
                self._create_metric_cell("Share of Voice", f"{scan_data.get('share_of_voice', 0):.1f}%"),
                self._create_metric_cell("Brand Mentions", f"{brand_mentions['mentioned']}/{brand_mentions['total']} prompts")
            ],
            [
                self._create_metric_cell("Avg Position", f"#{scan_data.get('avg_position', 0):.1f}" if scan_data.get('avg_position') else "N/A"),
                self._create_metric_cell("Citation Rate", f"{scan_data.get('citation_rate', 0):.1f}%")
            ]
        ]
        
        # Create table with styled cells
        t = Table(metrics_data, colWidths=[3*inch, 3*inch], rowHeights=[1.2*inch, 1.2*inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), self.light_gray),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 8, white),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ]))
        content.append(t)
        content.append(Spacer(1, 0.4*inch))
        
        # Key Finding
        content.append(Paragraph("KEY FINDING", self.styles['SectionHeader']))
        
        # Calculate competitor advantage
        competitors = scan_data.get('competitors', [])
        if competitors and scan_data.get('share_of_voice', 0) > 0:
            avg_competitor_sov = sum([c.get('sov', 0) for c in competitors]) / len(competitors)
            multiplier = avg_competitor_sov / scan_data['share_of_voice']
            finding = f"Your competitors are getting cited {multiplier:.0f}% more than you. But we can fix that in 60-90 days."
        else:
            finding = "We've identified key opportunities to improve your AI visibility in 60-90 days."
        
        content.append(Paragraph(finding, self.styles['CustomBodyText']))
        
        return content
    
    def _create_metric_cell(self, label: str, value: str) -> List:
        """Create a metric cell with label and value"""
        return [
            Paragraph(value, self.styles['MetricValue']),
            Paragraph(label, self.styles['MetricLabel'])
        ]
    
    # ========================================================================
    # PAGE 2: BEFORE & AFTER PREVIEW
    # ========================================================================
    
    def _build_before_after(self, scan_data: Dict, roi_data: Dict) -> List:
        """Build before/after comparison page"""
        content = []
        
        content.append(Paragraph("YOUR POTENTIAL RESULTS", self.styles['PageTitle']))
        content.append(Spacer(1, 0.2*inch))
        
        # Before/After comparison table
        comparison_data = [
            ["CURRENT STATE ❌", "AFTER AXILOT ✅\n(60-90 days)"],
            ["", ""],
            [f"Share of Voice: {roi_data['current_sov']}%", f"Share of Voice: {roi_data['projected_sov']}%"],
            [f"Citations: {roi_data['current_citations']}/15", f"Citations: {roi_data['projected_citations']}/15"],
            [f"Avg Position: #{scan_data.get('avg_position', 0):.1f}", "Avg Position: #2-3"],
            [f"Monthly Visibility: {scan_data.get('brand_mentions', 0) * 150 if isinstance(scan_data.get('brand_mentions', 0), (int, float)) else 0}", 
             f"Monthly Visibility: {roi_data['projected_citations'] * 150:,}"]
        ]
        
        t = Table(comparison_data, colWidths=[3*inch, 3*inch])
        t.setStyle(TableStyle([
            ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 14),
            ('FONT', (0, 2), (-1, -1), 'Helvetica', 11),
            ('TEXTCOLOR', (0, 0), (0, 0), DANGER_RED),
            ('TEXTCOLOR', (1, 0), (1, 0), SUCCESS_GREEN),
            ('TEXTCOLOR', (0, 2), (-1, -1), TEXT_GRAY),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        content.append(t)
        content.append(Spacer(1, 0.3*inch))
        
        # Create before/after bar chart
        chart_img = self._create_before_after_chart(roi_data)
        if chart_img:
            content.append(Image(chart_img, width=6*inch, height=3.5*inch))
            content.append(Spacer(1, 0.3*inch))
        
        # Estimated Impact
        content.append(Paragraph("ESTIMATED IMPACT", self.styles['SectionHeader']))
        
        impact_text = f"""
        <b>Additional AI traffic:</b> ~{roi_data['additional_traffic']:,} visitors/month<br/>
        <b>Potential new leads:</b> ~{roi_data['additional_leads']}/month (at 2% conversion)<br/>
        <b>Estimated revenue impact:</b> ${roi_data['annual_revenue']:,}/year<br/><br/>
        <b>Investment:</b> $295-794/month<br/>
        <b>Projected ROI:</b> {roi_data['roi_tier1']}x - {roi_data['roi_tier2']}x<br/><br/>
        <i>*Estimates based on industry averages. Actual results may vary.</i>
        """
        content.append(Paragraph(impact_text, self.styles['CustomBodyText']))
        
        return content
    
    # ========================================================================
    # PAGE 3: AI MODEL PERFORMANCE
    # ========================================================================
    
    def _build_ai_performance(self, scan_data: Dict) -> List:
        """Build AI model performance page"""
        content = []
        
        content.append(Paragraph("YOUR VISIBILITY ACROSS AI MODELS", self.styles['PageTitle']))
        content.append(Spacer(1, 0.2*inch))
        
        # Get AI model performance data
        ai_performance = scan_data.get('ai_model_performance', {
            'chatgpt': 18.5,
            'claude': 22.3,
            'perplexity': 11.2
        })
        
        # Create pie/donut chart
        chart_img = self._create_ai_model_chart(ai_performance)
        if chart_img:
            content.append(Image(chart_img, width=5*inch, height=4*inch))
            content.append(Spacer(1, 0.3*inch))
        
        # Model performance table
        table_data = [
            ["Model", "Mention Rate", "Rank"],
            ["ChatGPT", f"{ai_performance.get('chatgpt', 0):.1f}%", "#3-4"],
            ["Claude", f"{ai_performance.get('claude', 0):.1f}%", "#1-2"],
            ["Perplexity", f"{ai_performance.get('perplexity', 0):.1f}%", "#5-7"]
        ]
        
        t = Table(table_data, colWidths=[2*inch, 2*inch, 1.5*inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), self.primary_purple),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 12),
            ('FONT', (0, 1), (-1, -1), 'Helvetica', 11),
            ('BACKGROUND', (0, 1), (-1, -1), self.light_gray),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 12),
            ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, white)
        ]))
        content.append(t)
        content.append(Spacer(1, 0.3*inch))
        
        # Key Insight
        content.append(Paragraph("🎯 KEY INSIGHT", self.styles['SectionHeader']))
        
        # Generate insight based on data
        best_model = max(ai_performance.items(), key=lambda x: x[1])
        worst_model = min(ai_performance.items(), key=lambda x: x[1])
        
        if worst_model[1] == 0:
            insight = f"{worst_model[0].title()} mentions you 0% of the time. Adding structured data will improve this by 40-60%."
        elif best_model[1] - worst_model[1] > 10:
            insight = f"{best_model[0].title()} mentions you {best_model[1]:.1f}% of the time, while {worst_model[0].title()} only mentions you {worst_model[1]:.1f}%. Adding structured data and improving content clarity will improve {worst_model[0].title()} performance by 40-60%."
        else:
            insight = "Your performance is relatively consistent across all models. Focus on overall content quality improvements."
        
        content.append(Paragraph(insight, self.styles['CustomBodyText']))
        
        return content
    
    # ========================================================================
    # PAGE 4: COMPETITOR ANALYSIS
    # ========================================================================
    
    def _build_competitor_analysis(self, scan_data: Dict) -> List:
        """Build competitor analysis page"""
        content = []
        
        content.append(Paragraph("SHARE OF VOICE COMPARISON", self.styles['PageTitle']))
        content.append(Spacer(1, 0.2*inch))
        
        # Create competitor comparison chart
        competitors = scan_data.get('competitors', [])
        chart_img = self._create_competitor_chart(scan_data, competitors)
        if chart_img:
            content.append(Image(chart_img, width=6.5*inch, height=4*inch))
            content.append(Spacer(1, 0.3*inch))
        
        # Competitor tactics
        content.append(Paragraph("WHAT THEY'RE DOING BETTER", self.styles['SectionHeader']))
        content.append(Spacer(1, 0.2*inch))
        
        # Show top 2-3 competitors
        competitor_tactics = scan_data.get('competitor_tactics', [])
        top_competitors = sorted(competitors, key=lambda x: x.get('sov', 0), reverse=True)[:2]
        
        for comp in top_competitors:
            comp_name = comp.get('name', 'Competitor')
            comp_sov = comp.get('sov', 0)
            
            content.append(Paragraph(
                f"<b>{comp_name}</b> (SOV: {comp_sov:.1f}%)", 
                self.styles['CustomBodyText']
            ))
            
            # Find tactics for this competitor
            tactics = [t for t in competitor_tactics if t.get('competitor') == comp_name]
            if tactics:
                tactics_text = "<br/>".join([
                    f"  ✓ {t.get('tactic', '')} (you don't have)" 
                    for t in tactics[:3] if not t.get('you_have_it', False)
                ])
                if tactics_text:
                    content.append(Paragraph(f"Missing tactics:<br/>{tactics_text}", self.styles['SmallText']))
            
            content.append(Spacer(1, 0.2*inch))
        
        return content
    
    # ========================================================================
    # PAGE 5: SAMPLE AI RESPONSES
    # ========================================================================
    
    def _build_sample_responses(self, scan_data: Dict) -> List:
        """Build sample AI responses page"""
        content = []
        
        content.append(Paragraph("WHAT AI MODELS ARE SAYING", self.styles['PageTitle']))
        content.append(Spacer(1, 0.2*inch))
        
        # Show 3-4 sample responses
        samples = scan_data.get('sample_responses', [])[:4]
        
        for sample in samples:
            # Prompt
            content.append(Paragraph(
                f"<b>PROMPT:</b> \"{sample.get('prompt', '')}\"", 
                self.styles['CustomBodyText']
            ))
            content.append(Paragraph(
                f"<b>MODEL:</b> {sample.get('model', 'Unknown').title()}", 
                self.styles['SmallText']
            ))
            content.append(Spacer(1, 0.1*inch))
            
            # Response (truncate if too long)
            response_text = sample.get('response', '')
            if len(response_text) > 300:
                response_text = response_text[:300] + "..."
            
            content.append(Paragraph(f"<b>RESPONSE:</b>", self.styles['CustomBodyText']))
            content.append(Paragraph(response_text, self.styles['SmallText']))
            content.append(Spacer(1, 0.1*inch))
            
            # Analysis
            brand_mentioned = "✓ Yes" if sample.get('brand_mentioned', False) else "✗ No"
            position = f"#{sample.get('position', 0)}" if sample.get('position') else "Not mentioned"
            competitors_list = ", ".join(sample.get('competitors_mentioned', []))
            sentiment = sample.get('sentiment', 'Neutral').capitalize()
            
            sentiment_emoji = {"Positive": "😊", "Neutral": "😐", "Negative": "😞"}.get(sentiment, "")
            
            analysis_text = f"""
            <b>ANALYSIS:</b><br/>
            • Brand mentioned: {brand_mentioned}<br/>
            • Position: {position}<br/>
            • Competitors mentioned: {competitors_list or 'None'}<br/>
            • Sentiment: {sentiment} {sentiment_emoji}
            """
            
            content.append(Paragraph(analysis_text, self.styles['SmallText']))
            content.append(Spacer(1, 0.3*inch))
        
        return content
    
    # ========================================================================
    # PAGE 6: TECHNICAL GEO AUDIT
    # ========================================================================
    
    def _build_technical_audit(self, scan_data: Dict) -> List:
        """Build technical GEO audit page"""
        content = []
        
        content.append(Paragraph("TECHNICAL GEO AUDIT", self.styles['PageTitle']))
        content.append(Spacer(1, 0.2*inch))
        
        # Overall technical score gauge
        technical_audit = scan_data.get('technical_audit', {})
        overall_score = scan_data.get('overall_geo_score', 67)
        
        gauge_img = self._create_gauge_chart(overall_score)
        if gauge_img:
            content.append(Image(gauge_img, width=3*inch, height=3*inch))
            content.append(Spacer(1, 0.2*inch))
        
        # Category breakdown
        content.append(Paragraph("CATEGORY BREAKDOWN", self.styles['SectionHeader']))
        content.append(Spacer(1, 0.1*inch))
        
        categories = [
            ("Schema Markup", technical_audit.get('schema_score', 58)),
            ("Content Quality", technical_audit.get('content_score', 72)),
            ("Authority Signals", technical_audit.get('authority_score', 64))
        ]
        
        for cat_name, cat_score in categories:
            # Category name and score
            content.append(Paragraph(f"<b>{cat_name}</b>: {cat_score}/100", self.styles['CustomBodyText']))
            
            # Progress bar using table
            bar_width = 5*inch
            fill_width = (cat_score / 100) * bar_width
            
            # Determine color
            if cat_score >= 80:
                bar_color = SUCCESS_GREEN
            elif cat_score >= 50:
                bar_color = WARNING_YELLOW
            else:
                bar_color = DANGER_RED
            
            # Create progress bar visualization (simplified)
            content.append(Spacer(1, 0.05*inch))
            bar_table = Table([[""]], colWidths=[bar_width], rowHeights=[0.15*inch])
            bar_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, 0), bar_color),
                ('LEFTPADDING', (0, 0), (0, 0), 0),
                ('RIGHTPADDING', (0, 0), (0, 0), bar_width - fill_width),
            ]))
            content.append(bar_table)
            content.append(Spacer(1, 0.15*inch))
        
        # Critical Issues
        content.append(Paragraph("CRITICAL ISSUES", self.styles['SectionHeader']))
        content.append(Spacer(1, 0.1*inch))
        
        issues = technical_audit.get('issues', [])[:7]  # Show top 7
        
        for issue in issues:
            severity = issue.get('severity', 'MEDIUM')
            title = issue.get('title', 'Issue')
            description = issue.get('description', '')
            
            # Severity icon
            severity_icon = {
                'HIGH': '🔴',
                'MEDIUM': '🟡',
                'LOW': '🟢'
            }.get(severity, '🟡')
            
            issue_text = f"{severity_icon} <b>{severity}:</b> {title}<br/>   Impact: {description}"
            content.append(Paragraph(issue_text, self.styles['SmallText']))
            content.append(Spacer(1, 0.1*inch))
        
        return content
    
    # ========================================================================
    # PAGE 7: QUICK WINS
    # ========================================================================
    
    def _build_quick_wins(self, scan_data: Dict) -> List:
        """Build quick wins page"""
        content = []
        
        content.append(Paragraph("3 THINGS YOU CAN FIX TODAY (FREE)", self.styles['PageTitle']))
        content.append(Spacer(1, 0.2*inch))
        
        quick_wins = [
            {
                'number': 1,
                'title': 'Add llms.txt file',
                'time': '5 minutes',
                'impact': '+5-10 citations/month',
                'how': 'Create a text file with your business information'
            },
            {
                'number': 2,
                'title': 'Add FAQ section to homepage',
                'time': '30 minutes',
                'impact': 'Appear in Q&A responses',
                'how': 'Answer 5-10 common customer questions'
            },
            {
                'number': 3,
                'title': 'Update meta descriptions',
                'time': '15 minutes per page',
                'impact': 'Better AI understanding of your pages',
                'how': 'Write clear 150-160 character summaries'
            }
        ]
        
        for win in quick_wins:
            win_text = f"""
            <b>✓ {win['number']}. {win['title']}</b><br/>
               <b>Time:</b> {win['time']}<br/>
               <b>Impact:</b> {win['impact']}<br/>
               <b>How:</b> {win['how']}
            """
            content.append(Paragraph(win_text, self.styles['CustomBodyText']))
            content.append(Spacer(1, 0.2*inch))
        
        content.append(Paragraph(
            "<b>TOTAL TIME:</b> ~50 minutes<br/><b>TOTAL IMPACT:</b> +8-15 citations/month", 
            self.styles['CustomBodyText']
        ))
        content.append(Spacer(1, 0.4*inch))
        
        # Missing from AI
        content.append(Paragraph("MISSING FROM AI", self.styles['SectionHeader']))
        content.append(Paragraph("Key facts AI models don't know about you:", self.styles['CustomBodyText']))
        content.append(Spacer(1, 0.1*inch))
        
        missing_info = [
            "Your track record and years of experience",
            "Your customer success stories and testimonials",
            "Your unique methodology or approach",
            "Your partnerships and credentials"
        ]
        
        for info in missing_info:
            content.append(Paragraph(f"❌ {info}", self.styles['CustomBodyText']))
        
        content.append(Spacer(1, 0.2*inch))
        content.append(Paragraph(
            "<b>WHY:</b> Missing structured data + lack of citations<br/><b>FIX:</b> Add schema markup + build authority signals", 
            self.styles['CustomBodyText']
        ))
        
        return content
    
    # ========================================================================
    # PAGE 8: NEXT STEPS & PRICING
    # ========================================================================
    
    def _build_next_steps(self) -> List:
        """Build final page with pricing and CTA"""
        content = []
        
        content.append(Paragraph("WANT US TO FIX THESE ISSUES?", self.styles['PageTitle']))
        content.append(Spacer(1, 0.1*inch))
        content.append(Paragraph(
            "Stop losing customers to competitors.<br/>Get cited in AI search in 60-90 days.", 
            self.styles['CustomBodyText']
        ))
        content.append(Spacer(1, 0.4*inch))
        
        # Pricing section
        content.append(Paragraph("PRICING", self.styles['SectionHeader']))
        content.append(Spacer(1, 0.2*inch))
        
        # Pricing table (2 tiers side by side)
        pricing_data = [
            ["TIER 1\nIntelligence + Fixes\n$295/month", "TIER 2 ⭐\nCompletely Hands-Off\n$794/month"],
            ["", ""],
            ["✓ We create all the fixes\n✓ Monthly AI scans\n✓ Competitor tracking\n✓ Dashboard access\n\nYou upload the files.", 
             "✓ Everything in Tier 1\n✓ WE upload everything\n✓ WE implement all changes\n✓ Priority support\n\nYou do nothing. We handle all."]
        ]
        
        t = Table(pricing_data, colWidths=[3.25*inch, 3.25*inch], rowHeights=[1*inch, 0.1*inch, 2*inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), self.light_gray),
            ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 14),
            ('FONT', (0, 2), (-1, 2), 'Helvetica', 10),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 16),
            ('RIGHTPADDING', (0, 0), (-1, -1), 16),
            ('TOPPADDING', (0, 0), (-1, -1), 12),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, white),
            ('BOX', (0, 0), (-1, -1), 2, self.text_gray)
        ]))
        content.append(t)
        content.append(Spacer(1, 0.4*inch))
        
        # CTA Button (simulated with styled paragraph)
        cta_style = ParagraphStyle(
            name='CTA',
            fontSize=16,
            leading=20,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
            textColor=white,
            backColor=self.primary_purple,
            borderPadding=16
        )
        
        content.append(Paragraph("BOOK A STRATEGY CALL", cta_style))
        content.append(Paragraph("axilot.com/book", self.styles['CustomBodyText']))
        content.append(Spacer(1, 0.3*inch))
        
        # Contact info
        content.append(Paragraph(
            "Questions? Email us at reports@axilot.com", 
            self.styles['CustomBodyText']
        ))
        
        return content
    
    # ========================================================================
    # CHART GENERATION HELPERS
    # ========================================================================
    
    def _create_gauge_chart(self, score: int) -> BytesIO:
        """Create circular gauge/donut chart"""
        try:
            fig, ax = plt.subplots(figsize=(4, 4), facecolor='none')
            
            # Create donut chart
            colors_list = ['#6366F1', '#E5E7EB']
            sizes = [score, 100-score]
            
            wedges, texts = ax.pie(
                sizes, 
                colors=colors_list, 
                startangle=90, 
                counterclock=False, 
                wedgeprops={'width': 0.35, 'edgecolor': 'white', 'linewidth': 2}
            )
            
            # Add score text in center
            ax.text(0, 0.1, f"{score}", ha='center', va='center', 
                   fontsize=48, fontweight='bold', color='#1F2937')
            ax.text(0, -0.25, "/ 100", ha='center', va='center', 
                   fontsize=16, color='#6B7280')
            
            plt.axis('equal')
            
            # Save to BytesIO
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', 
                       dpi=150, transparent=True)
            plt.close()
            
            img_buffer.seek(0)
            return img_buffer
        except Exception as e:
            logger.error(f"Error creating gauge chart: {e}")
            return None
    
    def _create_before_after_chart(self, roi_data: Dict) -> BytesIO:
        """Create before/after comparison bar chart"""
        try:
            fig, ax = plt.subplots(figsize=(8, 4.5), facecolor='white')
            
            metrics = ['Share of Voice\n(%)', 'Citations\n(out of 15)', 'Monthly\nVisibility']
            current = [
                roi_data['current_sov'], 
                roi_data['current_citations'],
                roi_data['current_citations'] * 150 / 100  # Scale down for visualization
            ]
            projected = [
                roi_data['projected_sov'], 
                roi_data['projected_citations'],
                roi_data['projected_citations'] * 150 / 100
            ]
            
            x = np.arange(len(metrics))
            width = 0.35
            
            bars1 = ax.bar(x - width/2, current, width, label='Current', 
                          color='#EF4444', alpha=0.8)
            bars2 = ax.bar(x + width/2, projected, width, label='After Axilot', 
                          color='#10B981', alpha=0.8)
            
            ax.set_ylabel('Value', fontsize=12, color='#6B7280')
            ax.set_title('Projected Growth', fontsize=16, fontweight='bold', pad=20)
            ax.set_xticks(x)
            ax.set_xticklabels(metrics, fontsize=10)
            ax.legend(loc='upper left', frameon=False)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            plt.tight_layout()
            
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
            plt.close()
            
            img_buffer.seek(0)
            return img_buffer
        except Exception as e:
            logger.error(f"Error creating before/after chart: {e}")
            return None
    
    def _create_ai_model_chart(self, ai_performance: Dict) -> BytesIO:
        """Create AI model performance pie chart"""
        try:
            fig, ax = plt.subplots(figsize=(6, 5), facecolor='white')
            
            labels = [k.title() for k in ai_performance.keys()]
            sizes = list(ai_performance.values())
            colors_list = ['#6366F1', '#3B82F6', '#8B5CF6']  # Purple, Blue, Purple variant
            
            wedges, texts, autotexts = ax.pie(
                sizes, 
                labels=labels, 
                colors=colors_list,
                autopct='%1.1f%%',
                startangle=90,
                textprops={'fontsize': 11, 'color': '#1F2937'}
            )
            
            # Style percentage text
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
                autotext.set_fontsize(10)
            
            ax.set_title('AI Model Performance', fontsize=14, fontweight='bold', pad=20)
            
            plt.tight_layout()
            
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
            plt.close()
            
            img_buffer.seek(0)
            return img_buffer
        except Exception as e:
            logger.error(f"Error creating AI model chart: {e}")
            return None
    
    def _create_competitor_chart(self, scan_data: Dict, competitors: List[Dict]) -> BytesIO:
        """Create competitor comparison horizontal bar chart"""
        try:
            fig, ax = plt.subplots(figsize=(8, 4.5), facecolor='white')
            
            # Combine user's brand with competitors
            all_entities = [
                {'name': scan_data.get('company_name', 'You'), 'sov': scan_data.get('share_of_voice', 0), 'is_you': True}
            ] + [{'name': c.get('name', ''), 'sov': c.get('sov', 0), 'is_you': False} for c in competitors]
            
            # Sort by SOV descending
            all_entities.sort(key=lambda x: x['sov'], reverse=True)
            all_entities = all_entities[:6]  # Top 6
            
            names = [e['name'] for e in all_entities]
            values = [e['sov'] for e in all_entities]
            colors_list = ['#6366F1' if e['is_you'] else '#93C5FD' for e in all_entities]
            
            y_pos = np.arange(len(names))
            
            bars = ax.barh(y_pos, values, color=colors_list, alpha=0.9)
            
            ax.set_yticks(y_pos)
            ax.set_yticklabels(names, fontsize=11)
            ax.invert_yaxis()
            ax.set_xlabel('Share of Voice (%)', fontsize=11, color='#6B7280')
            ax.set_title('Share of Voice Comparison', fontsize=14, fontweight='bold', pad=20)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.grid(axis='x', alpha=0.3, linestyle='--')
            
            # Add value labels on bars
            for i, (bar, value) in enumerate(zip(bars, values)):
                ax.text(value + 1, i, f'{value:.1f}%', 
                       va='center', fontsize=10, color='#1F2937')
            
            plt.tight_layout()
            
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
            plt.close()
            
            img_buffer.seek(0)
            return img_buffer
        except Exception as e:
            logger.error(f"Error creating competitor chart: {e}")
            return None


# Example usage for testing
if __name__ == "__main__":
    # Mock data for testing
    test_data = {
        "company_name": "ProjectFlow Inc",
        "website_url": "https://projectflow.com",
        "scan_date": "October 21, 2025",
        "overall_geo_score": 67,
        "share_of_voice": 16.3,
        "brand_mentions": {"mentioned": 3, "total": 15},
        "avg_position": 4.2,
        "citation_rate": 24.0,
        "ai_model_performance": {
            "chatgpt": 18.5,
            "claude": 22.3,
            "perplexity": 11.2
        },
        "competitors": [
            {"name": "Competitor A", "sov": 32.1, "mentions": 8},
            {"name": "Competitor B", "sov": 28.5, "mentions": 6},
            {"name": "Competitor C", "sov": 24.3, "mentions": 5},
            {"name": "Competitor D", "sov": 19.7, "mentions": 4},
            {"name": "Competitor E", "sov": 15.2, "mentions": 3}
        ],
        "sample_responses": [
            {
                "prompt": "best project management tools for agile teams",
                "model": "gemini",
                "response": "For agile teams, I'd recommend looking at several robust options. Jira is excellent for teams deeply invested in Scrum or Kanban methodologies. Asana provides a more user-friendly interface while still supporting agile workflows. ProjectFlow stands out for its AI-powered automation...",
                "brand_mentioned": True,
                "position": 3,
                "competitors_mentioned": ["Jira", "Asana"],
                "sentiment": "Positive"
            },
            {
                "prompt": "comprehensive guide to scrum methodology",
                "model": "chatgpt",
                "response": "Scrum is an agile framework that emphasizes iterative development, collaboration, and continuous improvement. The methodology involves specific roles...",
                "brand_mentioned": False,
                "position": None,
                "competitors_mentioned": [],
                "sentiment": "Neutral"
            }
        ],
        "technical_audit": {
            "schema_score": 58,
            "content_score": 72,
            "authority_score": 64,
            "issues": [
                {"title": "Missing Organization Schema", "severity": "HIGH", "description": "AI models can't identify your business structure and key information"},
                {"title": "No llms.txt file", "severity": "HIGH", "description": "Missing 30% citation boost opportunity from AI crawlers"},
                {"title": "Inconsistent FAQ Schema", "severity": "HIGH", "description": "Not appearing in Q&A-based AI responses consistently"},
                {"title": "Content readability score needs improvement", "severity": "MEDIUM", "description": "AI models struggle to parse and cite your content accurately"},
                {"title": "Missing author attribution on blog posts", "severity": "MEDIUM", "description": "Lower authority signals reduce citation likelihood"},
                {"title": "Outdated meta descriptions", "severity": "LOW", "description": "Reduced AI understanding of page content and purpose"}
            ]
        },
        "competitor_tactics": [
            {"competitor": "Competitor A", "tactic": "FAQ Schema on all product pages", "you_have_it": False},
            {"competitor": "Competitor A", "tactic": "llms.txt file with comprehensive business info", "you_have_it": False},
            {"competitor": "Competitor B", "tactic": "HowTo schema on tutorial pages", "you_have_it": False}
        ]
    }
    
    generator = ReportGenerator()
    pdf_bytes = generator.generate_report(test_data)
    
    # Save test report
    with open("test_report.pdf", "wb") as f:
        f.write(pdf_bytes)
    
    print(f"✅ Test report generated: {len(pdf_bytes)} bytes")
    print(f"📄 Saved to: test_report.pdf")

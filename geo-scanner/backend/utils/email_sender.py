"""
Email Sender - Sends professional report emails using Resend
Handles PDF attachments and personalized HTML templates
"""
import os
import base64
import logging
from typing import Dict, Optional
import resend
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env'))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailSender:
    """Sends professional report emails with PDF attachments using Resend"""
    
    def __init__(self):
        """Initialize email sender with Resend API key"""
        self.api_key = os.getenv('RESEND_API_KEY')
        if not self.api_key:
            raise ValueError("RESEND_API_KEY not found in environment variables")
        
        resend.api_key = self.api_key
        logger.info("EmailSender initialized with Resend API")
    
    def send_report_email(
        self,
        to_email: str,
        company_name: str,
        first_name: str,
        report_pdf: bytes,
        scan_summary: Dict
    ) -> bool:
        """
        Send report email with PDF attachment
        
        Args:
            to_email: Recipient email address
            company_name: Company name for personalization
            first_name: Recipient first name
            report_pdf: PDF file as bytes
            scan_summary: Dict with scan metrics:
                - share_of_voice: float
                - geo_score: int
                - issues_count: int
                - competitors_ahead: int
                - competitor_citations: int
        
        Returns:
            bool: True if sent successfully, False otherwise
        """
        logger.info(f"Sending report email to {to_email} for {company_name}")
        
        try:
            # Generate HTML body with data
            html_body = self._generate_html(
                first_name=first_name,
                company_name=company_name,
                **scan_summary
            )
            
            # Encode PDF for attachment
            pdf_base64 = base64.b64encode(report_pdf).decode('utf-8')
            
            # Send email with retry logic
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    params = {
                        "from": "reports@axilot.com",
                        "to": [to_email],
                        "subject": f"Your AI Search Report is Ready - {company_name}",
                        "html": html_body,
                        "attachments": [{
                            "filename": f"{company_name.replace(' ', '_')}_AI_Report.pdf",
                            "content": pdf_base64
                        }]
                    }
                    
                    email = resend.Emails.send(params)
                    
                    # Log success
                    logger.info(f"✅ Email sent successfully to {to_email}")
                    logger.info(f"   Email ID: {email['id']}")
                    logger.info(f"   Subject: {params['subject']}")
                    
                    return True
                    
                except Exception as e:
                    if attempt < max_retries - 1:
                        logger.warning(f"⚠️ Email send attempt {attempt + 1} failed, retrying...")
                        logger.warning(f"   Error: {str(e)}")
                        continue
                    else:
                        raise e
            
            return False
            
        except Exception as e:
            logger.error(f"❌ Failed to send email to {to_email}: {str(e)}")
            return False
    
    def _generate_html(
        self,
        first_name: str,
        company_name: str,
        share_of_voice: float,
        geo_score: int,
        issues_count: int,
        competitors_ahead: int,
        competitor_citations: int
    ) -> str:
        """Generate HTML email body with personalized data"""
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ text-align: center; padding: 30px 0; border-bottom: 3px solid #6366F1; }}
        .logo {{ font-size: 28px; font-weight: bold; color: #6366F1; }}
        .content {{ padding: 30px 0; }}
        .greeting {{ font-size: 18px; margin-bottom: 20px; }}
        .summary-box {{ background: #F9FAFB; border-left: 4px solid #6366F1; padding: 20px; margin: 20px 0; }}
        .metric {{ margin: 10px 0; font-size: 16px; }}
        .metric-label {{ font-weight: 600; color: #6366F1; }}
        .cta-button {{ display: inline-block; background: #6366F1; color: white; padding: 14px 30px; text-decoration: none; border-radius: 6px; font-weight: 600; margin: 20px 0; }}
        .cta-button:hover {{ background: #4F46E5; }}
        .upsell {{ background: #FEF3C7; border: 1px solid #FCD34D; padding: 20px; border-radius: 8px; margin: 30px 0; }}
        .upsell-title {{ font-size: 20px; font-weight: bold; color: #92400E; margin-bottom: 15px; }}
        .pricing {{ margin: 15px 0; }}
        .price-option {{ margin: 10px 0; font-size: 16px; }}
        .footer {{ text-align: center; padding: 20px 0; border-top: 1px solid #E5E7EB; color: #6B7280; font-size: 14px; margin-top: 40px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="logo">Axilot</div>
        </div>
        
        <div class="content">
            <div class="greeting">Hi {first_name},</div>
            
            <p>Your free AI visibility report for <strong>{company_name}</strong> is ready!</p>
            
            <div class="summary-box">
                <h3 style="margin-top: 0;">Executive Summary</h3>
                <div class="metric">
                    <span class="metric-label">Share of Voice:</span> {share_of_voice}%
                </div>
                <div class="metric">
                    <span class="metric-label">GEO Score:</span> {geo_score}/100
                </div>
                <div class="metric">
                    <span class="metric-label">Critical Issues Found:</span> {issues_count}
                </div>
                <div class="metric">
                    <span class="metric-label">Competitors Ahead of You:</span> {competitors_ahead}
                </div>
            </div>
            
            <p><strong>The bad news:</strong> Your competitors are getting cited {competitor_citations}x more than you in ChatGPT, Claude, and Perplexity.</p>
            
            <p><strong>The good news:</strong> We can fix this.</p>
            
            <a href="#" class="cta-button">View Full Report (PDF Attached)</a>
            
            <div class="upsell">
                <div class="upsell-title">Want Us to Fix These Issues?</div>
                <p>Stop losing customers to competitors. Get cited in AI search in 60-90 days.</p>
                
                <div class="pricing">
                    <div class="price-option">
                        <strong>Tier 1:</strong> $295/month - We create the fixes, you upload them
                    </div>
                    <div class="price-option">
                        <strong>Tier 2:</strong> $794/month - We create the fixes AND upload them (hands-off)
                    </div>
                </div>
                
                <a href="https://axilot.com/book" class="cta-button" style="background: #92400E;">Book a Strategy Call</a>
            </div>
            
            <p>Questions? Just reply to this email.</p>
            
            <p>Best,<br>The Axilot Team</p>
        </div>
        
        <div class="footer">
            <p>Axilot - Get Cited in AI Search</p>
            <p>Fort Lauderdale, FL</p>
        </div>
    </div>
</body>
</html>
        """
        
        return html
    
    def send_test_email(self, to_email: str) -> bool:
        """
        Send a test email to verify Resend configuration
        
        Args:
            to_email: Email address to send test to
            
        Returns:
            bool: True if sent successfully
        """
        logger.info(f"Sending test email to {to_email}")
        
        try:
            params = {
                "from": "reports@axilot.com",
                "to": [to_email],
                "subject": "Test Email - Axilot GEO Scanner",
                "html": """
                <html>
                <body>
                    <h2>Test Email</h2>
                    <p>This is a test email from the Axilot GEO Scanner.</p>
                    <p>If you received this, the email configuration is working correctly!</p>
                    <p>Best,<br>The Axilot Team</p>
                </body>
                </html>
                """
            }
            
            email = resend.Emails.send(params)
            logger.info(f"✅ Test email sent successfully to {to_email}")
            logger.info(f"   Email ID: {email['id']}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to send test email to {to_email}: {str(e)}")
            return False
    
    def validate_configuration(self) -> bool:
        """
        Validate that email configuration is working
        
        Returns:
            bool: True if configuration is valid
        """
        try:
            if not self.api_key:
                logger.error("❌ RESEND_API_KEY not found")
                return False
            
            if not self.api_key.startswith('re_'):
                logger.error("❌ Invalid Resend API key format")
                return False
            
            logger.info("✅ Email configuration is valid")
            return True
            
        except Exception as e:
            logger.error(f"❌ Configuration validation failed: {str(e)}")
            return False


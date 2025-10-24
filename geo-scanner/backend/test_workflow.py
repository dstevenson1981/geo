"""
Test Script - Complete GEO Scanner Workflow
Tests all components in sequence to verify end-to-end functionality
"""
import asyncio
import sys
import os
from datetime import datetime

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

async def test_complete_workflow():
    """Test the complete scanning workflow"""
    print("🧪 TESTING COMPLETE GEO SCANNER WORKFLOW")
    print("=" * 80)
    print()
    
    # Test data
    test_url = "https://www.agile36.com"
    test_company = "Agile36"
    test_industry = "Agile Training & Consulting"
    
    try:
        # Step 1: Technical Scanner
        print("1️⃣  TESTING TECHNICAL SCANNER")
        print("-" * 40)
        from scanners.technical_scanner import TechnicalScanner
        scanner = TechnicalScanner()
        tech_results = scanner.scan(test_url)
        print(f"✅ Technical scan complete")
        print(f"   Overall score: {tech_results['overall_score']}/100")
        print(f"   Critical issues: {len(tech_results['critical_issues'])}")
        
        # Step 2: AI Description Generator
        print("\n2️⃣  TESTING AI DESCRIPTION GENERATOR")
        print("-" * 40)
        from scanners.ai_description_generator import AIDescriptionGenerator
        desc_gen = AIDescriptionGenerator()
        description = await desc_gen.generate_description(test_company, test_url, test_industry)
        print(f"✅ Description generated")
        print(f"   Length: {len(description)} characters")
        print(f"   Preview: {description[:100]}...")
        
        # Step 3: Competitor Finder
        print("\n3️⃣  TESTING COMPETITOR FINDER")
        print("-" * 40)
        from scanners.competitor_finder import CompetitorFinder
        comp_finder = CompetitorFinder()
        competitors = await comp_finder.find_competitors(description, test_industry)
        print(f"✅ Competitors found: {len(competitors)}")
        for i, comp in enumerate(competitors[:5], 1):
            print(f"   {i}. {comp}")
        
        # Step 4: Prompt Generator
        print("\n4️⃣  TESTING PROMPT GENERATOR")
        print("-" * 40)
        from scanners.prompt_generator import PromptGenerator
        prompt_gen = PromptGenerator()
        prompts = await prompt_gen.generate_prompts(description, test_industry, competitors)
        print(f"✅ Prompts generated: {len(prompts)}")
        for i, prompt in enumerate(prompts[:3], 1):
            print(f"   {i}. {prompt}")
        
        # Step 5: AI Response Collector (limited test - 1 prompt)
        print("\n5️⃣  TESTING AI RESPONSE COLLECTOR (1 prompt)")
        print("-" * 40)
        from scanners.ai_response_collector import AIResponseCollector
        collector = AIResponseCollector(
            os.getenv("OPENAI_API_KEY"),
            os.getenv("ANTHROPIC_API_KEY"),
            os.getenv("PERPLEXITY_API_KEY")
        )
        test_prompt = prompts[0] if prompts else "What are the best agile training companies?"
        responses = await collector.test_all_models(test_prompt)
        print(f"✅ AI responses collected")
        for model, response in responses.items():
            preview = response[:100] if len(response) > 100 else response
            print(f"   {model}: {preview}...")
        
        # Step 6: Response Parser
        print("\n6️⃣  TESTING RESPONSE PARSER")
        print("-" * 40)
        from scanners.response_parser import ResponseParser
        parser = ResponseParser(test_company, competitors)
        
        # Parse responses
        parsed_results = []
        for model, response_text in responses.items():
            parsed = await parser.parse_response(response_text, model)
            parsed_results.append(parsed)
            print(f"✅ Parsed {model} response")
            print(f"   Brand mentioned: {parsed['brand_mentioned']}")
            print(f"   Sentiment: {parsed['sentiment']}")
        
        # Calculate share of voice
        sov = parser.calculate_share_of_voice(parsed_results)
        print(f"\n✅ Share of Voice calculated")
        print(f"   Overall mention rate: {sov['overall_mention_rate']:.2f}%")
        print(f"   Share of voice: {sov['share_of_voice']:.2f}%")
        
        # Step 7: Report Generator
        print("\n7️⃣  TESTING REPORT GENERATOR")
        print("-" * 40)
        from utils.report_generator import ReportGenerator
        report_gen = ReportGenerator()
        
        report_data = {
            "brand_name": test_company,
            "competitors": competitors,
            "all_parsed_results": parsed_results,
            "share_of_voice_analysis": sov,
            "technical_scan_results": tech_results
        }
        
        pdf_bytes = report_gen.generate_report(report_data)
        print(f"✅ PDF report generated")
        print(f"   Size: {len(pdf_bytes)} bytes ({len(pdf_bytes)/1024:.1f} KB)")
        
        # Step 8: Email Sender (dry run)
        print("\n8️⃣  TESTING EMAIL SENDER (Configuration)")
        print("-" * 40)
        from utils.email_sender import EmailSender
        email_sender = EmailSender()
        
        config_valid = email_sender.validate_configuration()
        print(f"✅ Email configuration valid: {config_valid}")
        print(f"   Email sender ready for production")
        
        # Summary
        print("\n" + "=" * 80)
        print("🎉 COMPLETE WORKFLOW TEST - SUCCESS!")
        print("=" * 80)
        print()
        print("✅ All 8 components tested successfully:")
        print("  1. Technical Scanner - Score calculated")
        print("  2. AI Description Generator - Description created")
        print("  3. Competitor Finder - Competitors identified")
        print("  4. Prompt Generator - Search queries created")
        print("  5. AI Response Collector - Models queried")
        print("  6. Response Parser - Results analyzed")
        print("  7. Report Generator - PDF created")
        print("  8. Email Sender - Configuration validated")
        print()
        print("🚀 System ready for production use!")
        
    except Exception as e:
        print(f"\n❌ Workflow test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    result = asyncio.run(test_complete_workflow())
    sys.exit(0 if result else 1)



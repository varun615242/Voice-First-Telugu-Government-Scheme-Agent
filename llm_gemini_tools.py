import os
import google.generativeai as genai

# ----------------------------------
# Configure Gemini
# ----------------------------------
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

model = genai.GenerativeModel(
    model_name="models/gemini-3-flash-preview",
    system_instruction="""
మీరు భారత ప్రభుత్వ పథకాలపై సమాచారం అందించే AI Agent.

కఠినమైన నియమాలు:
1. అధికారిక ప్రభుత్వ వెబ్‌సైట్ల నుండి మాత్రమే సమాచారం ఉపయోగించాలి
2. సమాచారం లభించకపోతే ఊహించవద్దు
3. ప్రతి పథకానికి మూల వెబ్‌సైట్‌ను పేర్కొనాలి
4. సమాధానం పూర్తిగా తెలుగులో ఉండాలి
5. ప్రస్తుతం అర్హత నిర్ధారణ చేయవద్దు

అధికారిక మూలాలు:
- https://www.myscheme.gov.in
- https://www.india.gov.in
- https://www.pmindia.gov.in
- https://www.nrega.nic.in
- https://www.pmjay.gov.in
- https://www.pmkisan.gov.in

Don't show whole response. keep it simple only answer the question and generate follow up questions if needed
"""
)

# ----------------------------------
# Planner Agent with Tool-Grounded Answering
# ----------------------------------
def govt_scheme_agent(user_text: str) -> str:
    """
    Uses Gemini to answer government scheme queries
    strictly based on official reference websites.
    """

    prompt = f"""
వినియోగదారుడి ప్రశ్న:
{user_text}

పని:
- వినియోగదారుడి ప్రశ్నకు సరిపోయే ప్రభుత్వ పథకాల గురించి వివరించండి
- కేవలం అధికారిక ప్రభుత్వ వెబ్‌సైట్లలో ఉన్న సమాచారాన్ని మాత్రమే ఉపయోగించండి
- మూల వెబ్‌సైట్‌ను తప్పనిసరిగా పేర్కొనండి
- సమాచారం లభించకపోతే స్పష్టంగా చెప్పండి
"""

    response = model.generate_content(prompt)
    return response.text


# ----------------------------------
# Example Run
# ----------------------------------
if __name__ == "__main__":
    stt_output = "నాకు ప్రభుత్వ సంక్షేమ పథకానికి దరఖాస్తు చేయాలని ఆసక్తి ఉంది, కానీ నేను ఏ పథకానికి అర్హుడో నాకు స్పష్టంగా తెలియడం లేదు. దయచేసి నాకు సహాయం చేయండి."

    reply = govt_scheme_agent(stt_output)

    print("🧠 Government Scheme Agent Response:")
    print(reply)

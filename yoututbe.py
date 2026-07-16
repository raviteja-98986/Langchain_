import os
from urllib.parse import urlparse, parse_qs

from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

# Load API key from .env
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AQ.Ab8RN6LnxKtwQ02WHzSNv2HRoXSXRxBirpvuFTEMUtVC07N_pA"
)

prompt = PromptTemplate(
    input_variables=["title", "transcript"],
    template="""
You are an expert technical note-taking assistant.

Video Title:
{title}

Your task is to convert the following YouTube transcript into clean, structured, and easy-to-revise study notes.

Instructions:
- Do not simply summarize the transcript.
- Organize the information logically.
- Remove filler words, repeated sentences, greetings, advertisements, and unrelated discussions.
- Preserve all important technical information.
- Use simple language while keeping the technical accuracy.
- If code is mentioned, explain what it does.
- If an example is given, include it.
- Highlight interview-important concepts.

Use the following format:

# Topic

## Overview

## Key Concepts

## Detailed Explanation

## Important Definitions

## Examples

## Best Practices

## Common Mistakes

## Interview Questions

## Quick Revision

Transcript:

{transcript}
"""
)

parser = StrOutputParser()

# -------------------------
# Get Video URL
# -------------------------

video_url = input("Enter YouTube URL: ")

# -------------------------
# Extract Video ID
# -------------------------

def get_video_id(url):
    parsed = urlparse(url)

    if parsed.hostname == "youtu.be":
        return parsed.path[1:]

    if parsed.hostname in ("www.youtube.com", "youtube.com"):
        return parse_qs(parsed.query)["v"][0]

    raise ValueError("Invalid YouTube URL")

video_id = get_video_id(video_url)

# -------------------------
# Fetch Transcript
# -------------------------

transcript_list = YouTubeTranscriptApi.get_transcript(video_id,languages=["hi"])

transcript = " ".join(
    chunk["text"] for chunk in transcript_list
)

# -------------------------
# LangChain Chain
# -------------------------

chain = prompt | model | parser

notes = chain.invoke({
    "title": "YouTube Video",
    "transcript": transcript
})

print(notes)
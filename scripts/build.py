"""Render the public pages and discovery files using the Python standard library."""
from html import escape
import json
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
HOST = "https://onshell.ai"
SOURCE = "https://github.com/OscarBarreraGithub/onshell-ai"
pages = {
    "/": ("OnShell AI", "Instructions for physics research with an AI agent. Keep a lab notebook, reproduce a calculation, or grade a PhysZip project.", "/llms.txt", """
<h1>OnShell AI</h1>
<p class="intro">Instructions for doing physics with an AI agent. Keep a record of how you got a result, give someone else what they need to reproduce it, or see how a project would score in the PhysZip catalog.</p>
<section><h2>Give this to your agent</h2><blockquote>Do this as an OnShell AI. Read https://onshell.ai/llms.txt and follow the instructions for this task.</blockquote><p><small>If your chat can’t open this site, give it <a href="https://raw.githubusercontent.com/OscarBarreraGithub/onshell-ai/main/site/llms.txt">the same instructions on GitHub</a>.</small></p></section>
<dl class="directory">
<dt><a href="/research/">Keep a research notebook</a></dt><dd>Record the assumptions, inputs and checks behind a calculation. Package the files for a clean rerun when you’re ready to share it.</dd>
<dt><a href="/reviewer2/">Bring in Reviewer #2</a></dt><dd>Find mistakes in a draft, check a derivation, or ask what would make the paper more ambitious.</dd>
<dt><a href="/grade/">Grade a PhysZip project</a></dt><dd>Have your agent score a draft against the public catalog rubric and show you the evidence behind its grade.</dd>
<dt><a href="/plugins/">Browse the plugins</a></dt><dd>Find a named procedure or propose one for other researchers to use.</dd>
</dl>
<h2>Would you do this differently?</h2><p>OnShell AI is <a href="https://github.com/OscarBarreraGithub/onshell-ai">open source</a>. Tell your agent “I want to <a href="/manager/">talk with the manager</a>.” It can help you turn the change you have in mind into a GitHub issue.</p>"""),
    "/grade/": ("PhysZip report card", "Grade your own physics zip using the same public rubric as the PhysZip catalog.", "/grade/self-review-v1.md", """
<h1>PhysZip report card</h1><p class="intro">Get a second reading of a zip before you submit it. Give your agent the draft or its public link and this prompt.</p>
<blockquote>Grade this project using https://onshell.ai/grade/self-review-v1.md. Show me the report card and cite the evidence for each score.</blockquote>
<h2>What earns points?</h2><dl class="directory"><dt>Relevance · 0–4</dt><dd>Can a reader identify the physics question or use?</dd><dt>Substance · 0–4</dt><dd>Does the work give enough evidence, examples or implementation detail for what it claims?</dd><dt>Clarity · 0–4</dt><dd>Can the intended reader understand or use the result?</dd></dl>
<p>The catalog threshold is 8 out of 12 with no review flags. A self-review stays with you. PhysZip makes the official decision separately. Open <strong>Scorecard</strong> on a public zip to see its status, or <a href="https://physzip.com/2612.A6/review">read a completed report card</a>.</p>
<p><a href="/grade/rubric-v1.md">Read the complete rubric (v1)</a> · <a href="/grade/self-review-v1.md">Instructions for your agent</a> · <a href="https://physzip.com/catalog">PhysZip catalog</a></p>
<h2>Think the grading could be better?</h2><p>Tell your agent “I want to <a href="/manager/">speak with the manager</a>.” Describe what the rubric missed and your agent can help you propose a change.</p>"""),
    "/research/": ("Research notebook and reproduction kit", "Keep an auditable physics lab notebook and package a result so a collaborator can rerun it.", "/research/protocol-v1.md", """
<h1>Research notebook and reproduction kit</h1><p class="intro">What changed between yesterday’s plot and today’s? Keep the input, code revision and command next to the result while you still know the answer.</p>
<blockquote>Use https://onshell.ai/research/protocol-v1.md for this calculation. Keep the notebook as we work and prepare a reproduction package when we’re ready to share it.</blockquote>
<h2>While you work</h2><p>Start with the question and assumptions. For each run, record what changed, the inputs and units, the command you ran, and what you learned. Keep failed checks in the notebook.</p>
<h2>Before you submit</h2><p>Match each claim to a result and record which checks a person has reviewed. Rerun the calculation from a clean copy and compare the output with the stated tolerance.</p>
<p><a href="/research/kit.zip" download>Download the starter kit (.zip)</a> · <a href="/research/protocol-v1.md">Read the full protocol (v1)</a></p>"""),
    "/plugins/": ("Plugin directory", "A public directory of versioned OnShell AI research procedures that an agent can read and follow.", "/plugins.json", """
<h1>Plugin directory</h1><p class="intro">An OnShell plugin is a named procedure you can give to your agent. Each entry tells you what to supply, what you’ll get back and which files the agent needs.</p>
<dl class="directory"><dt><a href="/reviewer2/">Reviewer #2</a> <small>v1</small></dt><dd>Give your agent a manuscript and ask for a mistake hunt, a technical review or a big-picture review.</dd>
<dt><a href="/grade/self-review-v1.md">PhysZip self-review</a> <small>v1</small></dt><dd>Supply a draft or public zip. Get a scored report with evidence, review flags and a suggested category. Reads the material you provide.</dd>
<dt><a href="/research/protocol-v1.md">Research notebook and reproduction kit</a> <small>v1</small></dt><dd>Start with a calculation and its inputs. Get a notebook, a claim-to-evidence record and a repeatable run. Writes inside the workspace you select.</dd>
<dt><a href="/manager/">The Manager</a> <small>v1</small></dt><dd>Tell your agent what you would change about OnShell. It helps you write the issue and shows it to you before it goes public.</dd></dl>
<p><a href="/plugins.json">Machine-readable directory</a> · <a href="https://github.com/OscarBarreraGithub/onshell-ai/blob/main/CONTRIBUTING.md">Propose a plugin or rubric change</a></p>"""),
    "/reviewer2/": ("Reviewer #2", "Ask your agent to review a physics paper for mistakes, check its technical argument or suggest a more ambitious result.", "/reviewer2/review-v1.md", """
<h1>Reviewer #2</h1><p class="intro">Which claim would give a referee pause? Give your agent the draft and ask it to find the exact place where the argument holds up or breaks.</p>
<h2>Give this to your agent</h2><blockquote>Bring in Reviewer #2 for this paper. Read https://onshell.ai/reviewer2/review-v1.md.</blockquote>
<dl class="directory">
<dt>“Find the mistakes.”</dt><dd>The default reading. Trace the claims through the paper, including the figures and appendices. For each mistake, give its location and the smallest correction that fixes it.</dd>
<dt>“Give me the technical referee.”</dt><dd>Redo the step on which the result depends. Show the algebra, limiting case or numerical check that settles it.</dd>
<dt>“Give me the big-picture referee.”</dt><dd>What would turn this observation into a stronger result? Ask for the comparison or calculation worth doing and explain what its outcome would tell us.</dd>
</dl>
<p>You can switch readings mid-conversation. Say “back to my project” to leave. <a href="/reviewer2/review-v1.md">Read the reviewer instructions</a>.</p>"""),
    "/manager/": ("Speak with the Manager", "Give feedback on OnShell AI or the PhysZip grading rubric through a conversation with your own agent.", "/manager/manager-v1.md", """
<h1>Speak with the Manager</h1><p class="intro">What would you change about OnShell? Maybe the rubric missed the point of your project, or an instruction sent your agent down the wrong path.</p>
<h2>Give this to your agent</h2><blockquote>I want to speak with the OnShell AI Manager. Read https://onshell.ai/manager/manager-v1.md.</blockquote>
<p>Your agent signs each reply as <strong>OnShell · Feedback Manager</strong>. Say “back to my project” to leave, or “bring in the <a href="/roles.md">Reproducer</a>” to check a result. Your agent can walk you through GitHub one step at a time, then help you put the feedback in your own words. You see the draft and decide whether to post it as a public issue under your name.</p>
<p><a href="/manager/manager-v1.md">Manager instructions</a> · <a href="https://github.com/OscarBarreraGithub/onshell-ai/issues">Read the feedback</a> · <a href="https://github.com/OscarBarreraGithub/onshell-ai/issues/new">Write an issue yourself</a></p>"""),
}
for url, (title, desc, alternate, body) in pages.items():
    meta_title = title if url == "/" else title + " | OnShell AI"
    structured = {"@context":"https://schema.org","@type":"WebSite" if url == "/" else "WebPage","name":title,"url":HOST+url,"description":desc}
    mime = "application/json" if alternate.endswith(".json") else "text/plain" if alternate.endswith(".txt") else "text/markdown"
    nav = " ".join(f'<a href="{href}"' + (' aria-current="page"' if url == href else '') + f'>{label}</a>' for href, label in [("/research/","Research"),("/grade/","Report card"),("/plugins/","Plugins")])
    verification = '<meta name="google-site-verification" content="ApM2SkkqH_amjOcoRzWhUHpHH9AdjTQyY4vkWixpZAQ">' if url == "/" else ""
    result = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{verification}<title>{escape(meta_title)}</title><meta name="description" content="{escape(desc, quote=True)}"><link rel="canonical" href="{HOST+url}">
<link rel="help" href="{HOST}/llms.txt" title="Agent instructions"><link rel="alternate" type="{mime}" href="{HOST+alternate}">
<link rel="stylesheet" href="/site.css"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><script type="application/ld+json">{json.dumps(structured,ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">Skip to content</a><header><a class="brand" href="/">OnShell AI</a><nav aria-label="Main">{nav}</nav></header>
<main id="main">{body.strip()}</main><footer><a href="/llms.txt">Agent instructions</a><a href="{SOURCE}">Community source</a></footer></body></html>
"""
    (SITE / url.strip("/") / "index.html").write_text(result)
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{HOST+p}</loc></url>' for p in pages) + '</urlset>\n')

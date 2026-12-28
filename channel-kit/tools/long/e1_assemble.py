"""Assemble Explainer E1 from e1_slides.py scenes + per-block VO (sNN.wav + sNN.words.json), reusing iq1_assemble.
Usage: python e1_assemble.py SCENES_DIR AUDIO_DIR OUT.mp4 s01 ... s16"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iq1_assemble as A

A.CUES = {
    "s01b": "ill give you one simple map", "s03b": "so plugin names now read", "s05b": "the key point",
    "s07b": "the docs use a nice example", "s08b": "take a service request", "s09b": "the docs describe five steps",
    "s10b": "heres where id be careful", "s12b": "the docs list examples", "s13b": "one detail that matters",
    "s14b": "and its governed", "s16b": "so the map", "s16c": "tell me in the comments",
}
A.CHAP = {"s01": "Intro", "s03": "Now Assist is now ServiceNow Otto", "s04": "The map: 5 layers", "s05": "Generative AI skills",
          "s06": "AI agents", "s07": "Agentic workflows & the Orchestrator", "s08": "Skill or agent?", "s09": "AI Agent Studio",
          "s10": "Automation opportunities", "s11": "AI Skill Kit vs AI Agent Studio", "s12": "AI specialists",
          "s13": "Licensing: Foundation, Advanced, Prime", "s14": "Where users meet it & governance",
          "s15": "Upgrade watch-out", "s16": "My take & recap"}
A.CAPFIX = A.CAPFIX + [(r"\bService ?Now [Aa]uto\b", "ServiceNow Otto"), (r"\b[Aa]uto panel\b", "Otto panel"),
                       (r"\b[Aa]uto for [Vv]irtual", "Otto for Virtual"), (r"\b[Aa]uto,", "Otto,"), (r"\bdescribe [Aa]uto\b", "describe Otto"),
                       (r"\b[Aa]uto-? ?formally [Nn]ow [Aa]ssist", "Otto, formerly Now Assist,"), (r"^Auto\.$", "Otto."), (r"\bplug-in", "plugin")]
if __name__ == "__main__": A.main()

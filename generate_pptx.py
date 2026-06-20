from zipfile import ZipFile, ZIP_DEFLATED


SLIDES = [
    (
        "Jarvis Portfolio Market Review",
        [
            "Yama",
            "5G AI Security Capstone V2",
            "Ripple Reply",
            "Jarvis ecosystem apps",
        ],
    ),
    (
        "Portfolio Summary",
        [
            "Jarvis is the shell and demo layer",
            "Yama is the flagship enterprise product",
            "5G AI is the specialist telecom / private-5G product",
            "Ripple Reply is the business messaging workflow product",
        ],
    ),
    (
        "Yama Market Value",
        [
            "AD exposure and identity security are large enterprise pain areas",
            "Posture scoring, findings, and response workflows are commercially legible",
            "Strongest strategic category in the portfolio",
            "Identity security signal: Palo Alto agreed to buy CyberArk for $25B in 2025",
        ],
    ),
    (
        "5G AI Market Value",
        [
            "Telecom, private 5G, and industrial security niche",
            "Strong technical differentiation",
            "Credible B2B angle for labs and private network operators",
            "Adjacent market signal: private managed 4G/5G network market could grow from $2.2B in 2023 to $45.3B by 2033",
        ],
    ),
    (
        "Ripple Reply Market Value",
        [
            "Messaging workflow and conversational commerce opportunity is large",
            "WhatsApp scale is massive",
            "Best value is in business workflow tooling, not unsupported client behavior",
            "Highest upside and highest platform risk",
        ],
    ),
    (
        "Jarvis and Ecosystem Apps",
        [
            "Jarvis should be positioned as the portfolio OS shell",
            "Best use is orchestration, navigation, operator workflow, and demos",
            "Nightfall scanner and other runtime apps should be presented as modules",
        ],
    ),
    (
        "GitHub Reality Today",
        [
            "Implementation work exists",
            "Public traction is still early",
            "Need README positioning, screenshots, and business framing",
            "GitHub visitors should immediately see market value and product relevance",
        ],
    ),
    (
        "Commercial Priority",
        [
            "1. Yama",
            "2. 5G AI Security Capstone V2",
            "3. Ripple Reply",
            "Jarvis: operating shell, not necessarily the primary monetization layer",
        ],
    ),
    (
        "What Should Happen Next",
        [
            "Publish market review in every repo",
            "Add screenshots and architecture proof",
            "Standardize landing pages",
            "Push Yama as flagship, 5G AI as specialist proof, and Ripple Reply as business workflow tooling",
        ],
    ),
    (
        "Final Recommendation",
        [
            "The portfolio has real commercial logic",
            "Yama is the strongest near-term enterprise candidate",
            "5G AI adds specialist differentiation",
            "Ripple Reply has scale potential if positioned correctly",
            "Jarvis should unify the story",
        ],
    ),
]


def escape_xml(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def slide_xml(title: str, bullets: list[str]) -> str:
    body_lines = []
    for bullet in bullets:
        body_lines.append(
            f"""
        <a:p>
          <a:pPr lvl="0"/>
          <a:r><a:rPr lang="en-US" sz="2400"/><a:t>{escape_xml(bullet)}</a:t></a:r>
        </a:p>""".rstrip()
        )
    body = "\n".join(body_lines)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
 <p:cSld>
  <p:spTree>
   <p:nvGrpSpPr>
    <p:cNvPr id="1" name=""/>
    <p:cNvGrpSpPr/>
    <p:nvPr/>
   </p:nvGrpSpPr>
   <p:grpSpPr>
    <a:xfrm>
     <a:off x="0" y="0"/>
     <a:ext cx="0" cy="0"/>
     <a:chOff x="0" y="0"/>
     <a:chExt cx="0" cy="0"/>
    </a:xfrm>
   </p:grpSpPr>
   <p:sp>
    <p:nvSpPr>
     <p:cNvPr id="2" name="Title 1"/>
     <p:cNvSpPr/>
     <p:nvPr>
      <p:ph type="title"/>
     </p:nvPr>
    </p:nvSpPr>
    <p:spPr/>
    <p:txBody>
     <a:bodyPr/>
     <a:lstStyle/>
     <a:p>
      <a:r><a:rPr lang="en-US" sz="3000" b="1"/><a:t>{escape_xml(title)}</a:t></a:r>
      <a:endParaRPr lang="en-US"/>
     </a:p>
    </p:txBody>
   </p:sp>
   <p:sp>
    <p:nvSpPr>
     <p:cNvPr id="3" name="Content Placeholder 2"/>
     <p:cNvSpPr txBox="1"/>
     <p:nvPr>
      <p:ph type="body" idx="1"/>
     </p:nvPr>
    </p:nvSpPr>
    <p:spPr/>
    <p:txBody>
     <a:bodyPr/>
     <a:lstStyle/>
{body}
    </p:txBody>
   </p:sp>
  </p:spTree>
 </p:cSld>
 <p:clrMapOvr>
  <a:masterClrMapping/>
 </p:clrMapOvr>
</p:sld>
"""


def slide_rel() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
</Relationships>
"""


def content_types(slide_count: int) -> str:
    overrides = [
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
        '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
    ]
    for i in range(1, slide_count + 1):
        overrides.append(
            f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        )
    body = "\n  ".join(overrides)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  {body}
</Types>
"""


def root_rels() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>
"""


def presentation_xml(slide_count: int) -> str:
    slide_ids = []
    for i in range(1, slide_count + 1):
        slide_ids.append(f'<p:sldId id="{255 + i}" r:id="rId{i + 1}"/>')
    slide_id_body = "\n    ".join(slide_ids)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst>
    <p:sldMasterId id="2147483648" r:id="rId1"/>
  </p:sldMasterIdLst>
  <p:sldIdLst>
    {slide_id_body}
  </p:sldIdLst>
  <p:sldSz cx="9144000" cy="6858000" type="screen4x3"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>
"""


def presentation_rels(slide_count: int) -> str:
    rels = [
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
    ]
    for i in range(1, slide_count + 1):
        rels.append(
            f'<Relationship Id="rId{i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
        )
    body = "\n  ".join(rels)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  {body}
</Relationships>
"""


def slide_master_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
 <p:cSld name="Office Theme">
  <p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>
  <p:spTree>
   <p:nvGrpSpPr>
    <p:cNvPr id="1" name=""/>
    <p:cNvGrpSpPr/>
    <p:nvPr/>
   </p:nvGrpSpPr>
   <p:grpSpPr>
    <a:xfrm>
     <a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>
    </a:xfrm>
   </p:grpSpPr>
  </p:spTree>
 </p:cSld>
 <p:clrMap accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" bg1="lt1" bg2="lt2" folHlink="folHlink" hlink="hlink" tx1="dk1" tx2="dk2"/>
 <p:sldLayoutIdLst>
  <p:sldLayoutId id="1" r:id="rId1"/>
 </p:sldLayoutIdLst>
 <p:txStyles>
  <p:titleStyle/>
  <p:bodyStyle/>
  <p:otherStyle/>
 </p:txStyles>
</p:sldMaster>
"""


def slide_master_rels() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>
"""


def slide_layout_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="titleAndContent" preserve="1">
 <p:cSld name="Title and Content">
  <p:spTree>
   <p:nvGrpSpPr>
    <p:cNvPr id="1" name=""/>
    <p:cNvGrpSpPr/>
    <p:nvPr/>
   </p:nvGrpSpPr>
   <p:grpSpPr>
    <a:xfrm>
     <a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>
    </a:xfrm>
   </p:grpSpPr>
  </p:spTree>
 </p:cSld>
 <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>
"""


def slide_layout_rels() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"/>
"""


def theme_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Office Theme">
  <a:themeElements>
    <a:clrScheme name="Office">
      <a:dk1><a:srgbClr val="000000"/></a:dk1>
      <a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>
      <a:dk2><a:srgbClr val="1F1F1F"/></a:dk2>
      <a:lt2><a:srgbClr val="F5F5F5"/></a:lt2>
      <a:accent1><a:srgbClr val="1E3A8A"/></a:accent1>
      <a:accent2><a:srgbClr val="0F766E"/></a:accent2>
      <a:accent3><a:srgbClr val="B45309"/></a:accent3>
      <a:accent4><a:srgbClr val="7C2D12"/></a:accent4>
      <a:accent5><a:srgbClr val="374151"/></a:accent5>
      <a:accent6><a:srgbClr val="111827"/></a:accent6>
      <a:hlink><a:srgbClr val="2563EB"/></a:hlink>
      <a:folHlink><a:srgbClr val="7C3AED"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="Office">
      <a:majorFont><a:latin typeface="Aptos Display"/></a:majorFont>
      <a:minorFont><a:latin typeface="Aptos"/></a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="Office">
      <a:fillStyleLst/>
      <a:lnStyleLst/>
      <a:effectStyleLst/>
      <a:bgFillStyleLst/>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>
"""


def core_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:dcterms="http://purl.org/dc/terms/"
 xmlns:dcmitype="http://purl.org/dc/dcmitype/"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>Jarvis Capstones Market Review</dc:title>
  <dc:creator>OpenAI Codex</dc:creator>
  <cp:lastModifiedBy>OpenAI Codex</cp:lastModifiedBy>
</cp:coreProperties>
"""


def app_xml(slide_count: int) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
 xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Microsoft Office PowerPoint</Application>
  <Slides>{slide_count}</Slides>
  <Notes>0</Notes>
  <HiddenSlides>0</HiddenSlides>
  <MMClips>0</MMClips>
  <PresentationFormat>On-screen Show (4:3)</PresentationFormat>
</Properties>
"""


def build_pptx(path: str) -> None:
    with ZipFile(path, "w", ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types(len(SLIDES)))
        zf.writestr("_rels/.rels", root_rels())
        zf.writestr("docProps/core.xml", core_xml())
        zf.writestr("docProps/app.xml", app_xml(len(SLIDES)))
        zf.writestr("ppt/presentation.xml", presentation_xml(len(SLIDES)))
        zf.writestr("ppt/_rels/presentation.xml.rels", presentation_rels(len(SLIDES)))
        zf.writestr("ppt/slideMasters/slideMaster1.xml", slide_master_xml())
        zf.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", slide_master_rels())
        zf.writestr("ppt/slideLayouts/slideLayout1.xml", slide_layout_xml())
        zf.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", slide_layout_rels())
        zf.writestr("ppt/theme/theme1.xml", theme_xml())
        for index, (title, bullets) in enumerate(SLIDES, start=1):
            zf.writestr(f"ppt/slides/slide{index}.xml", slide_xml(title, bullets))
            zf.writestr(f"ppt/slides/_rels/slide{index}.xml.rels", slide_rel())


if __name__ == "__main__":
    build_pptx("/home/shetty/market-review/Jarvis_Capstones_Market_Review.pptx")

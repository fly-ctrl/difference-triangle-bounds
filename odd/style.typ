#let ink = rgb("#192d3c")
#let accent = rgb("#006760")
#let rulecolor = rgb("#abc4c4")
#let gray = rgb("#47606e")
#let bar() = line(length:100%, stroke:0.52pt+rulecolor)
#let note(title, short, body) = {
  set document(title:title, date:none)
  set page(paper:"a4", margin:(x:21mm, top:23mm, bottom:22mm),
    header:context {
      set text(size:8.8pt, font:"Libertinus Serif", fill:accent, weight:"semibold")
      [DIFFERENCE TRIANGLE SETS #h(1fr) #upper(short)]
      v(3pt)
      bar()
    },
    footer:context {
      bar()
      v(2pt)
      set text(size:9pt, fill:gray)
      [18 December 2026 #h(1fr) #counter(page).display("1")]
    })
  set text(font:"Libertinus Serif", size:11.2pt, fill:ink, lang:"en")
  set par(justify:true, leading:0.52em, spacing:0.8em)
  set heading(numbering:none)
  show heading.where(level:1): it => block(above:13pt, below:7pt, sticky:true)[#text(size:14.4pt, weight:"bold", fill:accent,it.body)]
  show heading.where(level:2): it => block(above:10pt, below:5pt, sticky:true)[#text(size:12pt, weight:"bold", it.body)]
  show math.equation.where(block:true):set block(above:0.7em,below:0.7em,breakable:false)
  show raw: set text(font:"DejaVu Sans Mono", size:0.86em)
  show link: set text(fill:accent)
  set table(stroke:none,inset:(x:5pt,y:3.5pt),align:center+horizon)
  block(below:12pt)[#set par(justify:false,leading:0.52em)
    #text(size:22pt,weight:"bold",fill:ink,title)]
  body
}
#let abstract(body) = block(width:100%, inset:(left:10pt, right:3pt, y:2pt),
  stroke:(left:1.45pt+accent),above:0pt,below:12pt)[#set text(size:11.2pt)
   #body]
#let caption(body) = block(above:4pt,below:6pt)[#text(size:9.8pt,fill:gray,body)]
#let ref(body) = block(above:5pt,below:5pt)[#set par(justify:false, leading:0.42em)
    #text(size:10pt, body)]
#let disclosure(body) = block(above:10pt,inset:(top:6pt),stroke:(top:0.45pt+rulecolor))[
  #set par(leading:0.44em)
  #text(size:9.6pt,fill:gray)[*Research contributions.* #body]]
#let top = table.hline(stroke:0.75pt+accent)
#let mid = table.hline(stroke:0.5pt+rulecolor)

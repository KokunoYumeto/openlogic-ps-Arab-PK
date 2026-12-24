# منځنے منطق

_منځنے منطق_ د _[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_
پښتو ژباړه ده، چې د مايکل هالېټ او ريچرډ زاک درسي کتاب دے پر بنسټيزې سټ تيورۍ، د لومړۍ درجې
پر منطق او د ګوډل د ناتکميلۍ پر قضيو۔ دا کتاب د مکګيل د پوهنتون د Intermediate Logic کورس
دپاره جوړ شوے دے او پر Open Logic Project ولاړ دے۔

د مصنوعي ځيرکتيا پښتو ژباړه، بې له انساني بياکتنې (د KokunoYumeto ټولګه)۔ د دې کتاب
خپل متنونه Claude Opus 5.5 (Anthropic, effort xhigh) ژباړلي دي۔ د بابونو هغه لنډيزونه چې دا
کتاب ئې له _سټونه، منطق، محاسبه_ سره شريکوي (د 1–4، 6–8 او 10–12 بابونو لنډيزونه)، د هغه
کتاب له پښتو ژباړې څخه اخيستل شوي دي، چې Claude Opus 5.5 (Anthropic, effort max) ژباړلې ده؛
او هغه لنډيزونه چې له _ناتکميلي او محاسبه کېدنه_ سره ئې شريکوي (د 14، 16، 17 او 19 بابونو
لنډيزونه)، د هغه کتاب له پښتو ژباړې څخه دي، چې Claude Opus 5.5 (Anthropic, effort xhigh)
ژباړلې ده۔ بابونه ئې د [Open Logic Project د پښتو ژباړې](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK) بابونه دي، او هغه
ماډلونه چې بابونه ئې ژباړلي دي، د ژباړې په README کښې نومول شوي دي۔

دا فولډر يوازې د کتاب خپل LaTeX فايلونه لري۔ نور مواد په
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ او د
هغه په پښتو ژباړه کښې دي۔

د جوړولو دپاره:

- _Open Logic Text_ له [GitHub](https://github.com/OpenLogicProject/OpenLogic/)
  څخه ښکته کړئ، او [انځورونه](https://github.com/OpenLogicProject/photos)
  په `assets/photos` کښې او [پورټرېټونه](https://github.com/OpenLogicProject/portraits)
  په `assets/portraits` کښې کېږدئ۔
- پښتو ژباړه د هغې کاپي په `locale/ps` کښې کلون کړئ۔
- په `locale/ps/textbooks/intermediate-logic/` کښې
  `latexmk -r ../../latexmkrc il-screen.tex` وچلوئ، يا يوازې `make`۔

په git سره:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/openlogic-ps-Arab-PK.git ps
cd ps/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` په سکرين د لوستلو دپاره رنګينه نسخه جوړوي
(`il-screen-ps.pdf`)، او `il-print.tex` د Crown Quarto په اندازه د چاپ دپاره
تور او سپين نسخه، بې له پوښه (`il-print-ps.pdf`)۔ دواړه `il.tex` بار کوي،
چې پخپله کتاب لري؛ هغه بيا د `locale/ps/content/` ژباړل شوي متنونه ورګډوي۔

[![د Creative Commons جواز](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

د [مايکل هالېټ](https://www.mcgill.ca/philosophy/michael-frank-hallett) او [ريچرډ زاک](https://richardzach.org/)
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_
د [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
جواز لاندې خپرېږي؛ دا ژباړه هم۔ پر پوښ او په تصويرونو کښې پورټرېټونه د مېتيو لېډبېټر کار دے، د CC BY-NC 4.0 جواز لاندې؛
انځورونه خپل شرطونه لري چې د انځورونو په سرچينو کښې ښودل شوي دي۔

---
title: 'منځنے منطق: يوه پرانيستې پېژندنه'
lang: ps
dir: rtl
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  د مايکل هالېټ او ريچرډ زاک د پرانيستي درسي کتاب Intermediate Logic پښتو ژباړه، چې مصنوعي ځيرکتيا کړې ده: بنسټيزه سټ تيوري، د لومړۍ درجې منطق او د ګوډل د ناتکميلۍ قضيې
---

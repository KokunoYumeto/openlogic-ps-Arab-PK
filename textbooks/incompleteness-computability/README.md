# ناتکميلي او محاسبه کېدنه

_ناتکميلي او محاسبه کېدنه_ د _[Incompleteness and Computability](https://ic.openlogicproject.org/)_
پښتو ژباړه ده، چې د ريچرډ زاک درسي کتاب دے د ګوډل د ناتکميلۍ پر قضيو او د محاسبه کېدنې
پر تيورۍ۔ دا کتاب د کالګري د پوهنتون د Logic III کورس دپاره جوړ شوے دے او پر Open Logic
Project ولاړ دے۔ د بازګشتي تابعو تيوري، د نحو حسابي کول، د ناتکميلۍ لومړۍ او دويمه قضيه،
د حساب مدلونه، د دويمې درجې منطق او لامبډا حساب څېړي۔

د مصنوعي ځيرکتيا پښتو ژباړه، بې له انساني بياکتنې (د KokunoYumeto ټولګه)۔ د دې کتاب
خپل متنونه Claude Opus 5.5 (Anthropic, effort xhigh) ژباړلي دي؛ بابونه ئې د
[Open Logic Project د پښتو ژباړې](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK) بابونه دي، او هغه ماډلونه
چې بابونه ئې ژباړلي دي، د ژباړې په README کښې نومول شوي دي۔

دا فولډر يوازې د کتاب خپل LaTeX فايلونه لري۔ نور مواد په
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ او د
هغه په پښتو ژباړه کښې دي۔

د جوړولو دپاره:

- _Open Logic Text_ له [GitHub](https://github.com/OpenLogicProject/OpenLogic/)
  څخه ښکته کړئ، او [انځورونه](https://github.com/OpenLogicProject/photos)
  په `assets/photos` کښې او [پورټرېټونه](https://github.com/OpenLogicProject/portraits)
  په `assets/portraits` کښې کېږدئ۔
- پښتو ژباړه د هغې کاپي په `locale/ps` کښې کلون کړئ۔
- په `locale/ps/textbooks/incompleteness-computability/` کښې
  `latexmk -r ../../latexmkrc ic-screen.tex` وچلوئ، يا يوازې `make`۔

په git سره:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/openlogic-ps-Arab-PK.git ps
cd ps/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` په سکرين د لوستلو دپاره رنګينه نسخه جوړوي
(`ic-screen-ps.pdf`)، او `ic-print.tex` د Crown Quarto په اندازه د چاپ دپاره
تور او سپين نسخه، بې له پوښه (`ic-print-ps.pdf`)۔ دواړه `ic.tex` بار کوي،
چې پخپله کتاب لري؛ هغه بيا د `locale/ps/content/` ژباړل شوي متنونه ورګډوي۔

[![د Creative Commons جواز](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

د [ريچرډ زاک](https://richardzach.org/) _[Incompleteness and Computability](https://ic.openlogicproject.org/)_
د [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
جواز لاندې خپرېږي؛ دا ژباړه هم۔ پر پوښ او په تصويرونو کښې پورټرېټونه د مېتيو لېډبېټر کار دے، د CC BY-NC 4.0 جواز لاندې؛
انځورونه خپل شرطونه لري چې د انځورونو په سرچينو کښې ښودل شوي دي۔

---
title: 'ناتکميلي او محاسبه کېدنه: د ګوډل قضيو ته يوه پرانيستې پېژندنه'
lang: ps
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  د ريچرډ زاک د پرانيستي درسي کتاب Incompleteness and Computability پښتو ژباړه، چې مصنوعي ځيرکتيا کړې ده: د بازګشتي تابعو تيوري، د ګوډل د ناتکميلۍ قضيه، د حساب مدلونه، د دويمې درجې منطق او لامبډا حساب
---

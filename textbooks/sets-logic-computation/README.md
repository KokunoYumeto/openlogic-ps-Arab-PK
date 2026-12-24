# سټونه، منطق، محاسبه

[![سټونه، منطق، محاسبه](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-ps.png)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-screen-ps.pdf)

_سټونه، منطق، محاسبه_ د _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
پښتو ژباړه ده، چې د ريچرډ زاک د مابعدمنطق پېژندونکے درسي کتاب دے۔ دا
کتاب د سټونو ساده تيوري، د لومړۍ درجې منطق، د سېکوېنټ حساب او طبيعي
استنتاج، د بشپړتيا، د متناهي شاهد او د لوېنهايم–سکولم قضيې، ټورينګ
ماشينونه، او د درېدنې د مسئلې او د لومړۍ درجې منطق ناپرېکړتيا څېړي۔
د لېسانس دورې د هغو زده کوونکو دپاره دے چې په صوري منطق کښې يو څه
زده کړه لري، مثلاً هغه چې _[forall x](https://forallx.openlogicproject.org)_
ئې ورکوي۔

- [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-screen-ps.pdf)
- [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-print-ps.pdf)
- [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-print-cover-ps.pdf)

د مصنوعي ځيرکتيا پښتو ژباړه، بې له انساني بياکتنې (د KokunoYumeto
ټولګه)۔ د دې کتاب سريزه، د بابونو لنډيزونه او اصطلاحنامه Claude Opus 5.5
(Anthropic, effort max) ژباړلي دي؛ بابونه ئې د [Open Logic Project د
پښتو ژباړې](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/blob/main/README.md) بابونه دي، او هغه ماډلونه چې بابونه ئې
ژباړلي دي، د ژباړې په README کښې نومول شوي دي۔

دا فولډر يوازې د کتاب خپل LaTeX فايلونه او تصويرونه لري۔ نور مواد په
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ او د
هغه په پښتو ژباړه کښې دي۔

د جوړولو دپاره:

- _Open Logic Text_ له [GitHub](https://github.com/OpenLogicProject/OpenLogic/)
  څخه ښکته کړئ، او [انځورونه](https://github.com/OpenLogicProject/photos)
  په `assets/photos` کښې او [پورټرېټونه](https://github.com/OpenLogicProject/portraits)
  په `assets/portraits` کښې کېږدئ۔
- پښتو ژباړه د هغې کاپي په `locale/ps` کښې کلون کړئ۔
- په `locale/ps/textbooks/sets-logic-computation/` کښې
  `latexmk -r ../../latexmkrc slc-screen.tex` وچلوئ، يا يوازې `make`۔

په git سره:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/openlogic-ps-Arab-PK.git ps
cd ps/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` په سکرين د لوستلو دپاره رنګينه نسخه جوړوي
(`slc-screen-ps.pdf`)، او `slc-print.tex` د چاپ دپاره تور او سپين نسخه
(`slc-print-ps.pdf`)۔ دواړه `slc.tex` بار کوي، چې پخپله کتاب لري؛ هغه
بيا د `locale/ps/content/` ژباړل شوي متنونه ورګډوي۔

[![د Creative Commons جواز](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

د [ريچرډ زاک](https://richardzach.org/) _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
د [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
جواز لاندې خپرېږي؛ دا ژباړه هم۔ پر پوښ او په تصويرونو کښې پورټرېټونه د
مېتيو لېډبېټر کار دے، د CC BY-NC 4.0 جواز لاندې؛ انځورونه خپل شرطونه
لري چې د انځورونو په سرچينو کښې ښودل شوي دي۔

---
title: 'سټونه، منطق، محاسبه: مابعدمنطق ته يوه پرانيستې پېژندنه'
lang: ps
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  د ريچرډ زاک د مابعدمنطق د پرانيستي درسي کتاب Sets, Logic, Computation پښتو ژباړه، چې مصنوعي ځيرکتيا کړې ده: د لومړۍ درجې منطق د ثبوتونو تيوري او مدل تيوري، د بشپړتيا قضيه، د ټورينګ ماشينونو په وسيله محاسبه کېدنه او د لومړۍ درجې منطق ناپرېکړتيا
---

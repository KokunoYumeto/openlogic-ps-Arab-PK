# سټ تيوري: يوه پرانيستې پېژندنه

_سټ تيوري: يوه پرانيستې پېژندنه_ د _[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_
پښتو ژباړه ده، چې د ټيم بټن له خوا د سټ تيورۍ فلسفې ته يوه لنډه پېژندنه ده۔ د هغو زده کوونکو
دپاره ليکل شوې ده چې په منطق کښې لږ شاليد او د ښوونځي يو څه رياضيات لري۔ د دې متن ډېره برخه د
[ټيم بټن](https://www.nottub.com/) له _Open Set Theory_ څخه راغلې ده۔

د دې کتاب تر پاې پورې به ښايي لوستونکي زده کوونکي په دې اړه يو څه پوهه ولري:

- چې سټ تيوري ولې راپيدا شوه؛
- چې د رياضياتو لويې برخې څنګه سټ تيورۍ + حساب ته راکمولے شو؛
- چې حساب څنګه په سټ تيورۍ کښې ځاے پر ځاے کړو؛
- چې د سټ تجمعي تکراري تصور څه ته رسېږي؛
- چې څوک څنګه هڅه کولے شي د ZFC بديهي اصول توجيه کړي۔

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
- په `locale/ps/textbooks/set-theory/` کښې
  `latexmk -r ../../latexmkrc settheory-screen.tex` وچلوئ، يا يوازې `make`۔

په git سره:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/openlogic-ps-Arab-PK.git ps
cd ps/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` په سکرين د لوستلو دپاره رنګينه نسخه جوړوي
(`settheory-screen-ps.pdf`)، او `settheory-print.tex` د Crown Quarto په اندازه د چاپ دپاره
تور او سپين نسخه، بې له پوښه (`settheory-print-ps.pdf`)۔ دواړه `settheory.tex` بار کوي،
چې پخپله کتاب لري؛ هغه بيا د `locale/ps/content/` ژباړل شوي متنونه ورګډوي۔

[![د Creative Commons جواز](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

د [ټيم بټن](https://www.nottub.com/) _[Set Theory](https://st.openlogicproject.org/)_
د [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
جواز لاندې خپرېږي؛ دا ژباړه هم۔ پر پوښ پورټرېټونه د مېتيو لېډبېټر کار دے، د CC BY-NC 4.0 جواز لاندې۔

---
title: 'سټ تيوري: يوه پرانيستې پېژندنه'
lang: ps
dir: rtl
author:
- Tim Button
- Open Logic Project
description: |
  د ټيم بټن د پرانيستي درسي کتاب Set Theory پښتو ژباړه، چې مصنوعي ځيرکتيا کړې ده: سټ تيوري او د هغې فلسفه
---

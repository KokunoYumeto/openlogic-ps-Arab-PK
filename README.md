# د پرانيستي منطق متن په پښتو

دا زېرمتون د [Open Logic Text](https://openlogicproject.org/) پښتو ژباړه ده. Open Logic Text د منطق يو آزاد درسي کتاب دے چې له جلا جلا برخو جوړ دے. موضوعګانې ئې دا دي: سټونه، اړيکې او تابعې؛ بياني منطق او د لومړۍ درجې منطق؛ مدل تيوري؛ محاسبه کېدنه؛ ټورينګ ماشينونه؛ ناتکميلي؛ د دويمې درجې منطق؛ د لامبډا حساب؛ څو ارزښته منطق، نورمال مودالي منطقونه، شهودي منطق او د واقعيت خلاف شرطونه؛ د ثبوتونو تيوري؛ سټ تيوري؛ لارې چارې؛ تاريخ.

**[بشپړ متن (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/open-logic-complete-ps.pdf)**

**درسي کتابونه:**

- _[سټونه، منطق، محاسبه](textbooks/sets-logic-computation)_، د ريچرډ زاک د _Sets, Logic, Computation_ ژباړه: [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/slc-print-cover-ps.pdf)۔
- _[ناتکميلي او محاسبه کېدنه](textbooks/incompleteness-computability)_ (_Incompleteness and Computability_): [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/ic-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/ic-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/ic-print-cover-ps.pdf)۔
- _[بکسونه او الماسونه](textbooks/boxes-and-diamonds)_ (_Boxes and Diamonds_): [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/bd-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/bd-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/bd-print-cover-ps.pdf)۔
- _[سټ تيوري: يوه پرانيستې پېژندنه](textbooks/set-theory)_ (_Set Theory: An Open Introduction_): [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/settheory-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/settheory-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/settheory-print-cover-ps.pdf)۔
- _[منځنے منطق](textbooks/intermediate-logic)_ (_Intermediate Logic_): [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/il-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/il-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/il-print-cover-ps.pdf)۔
- _[که داسې وي نو څه؟](textbooks/what-if)_ (_What If?_): [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/wi-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/wi-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/wi-print-cover-ps.pdf)۔
- _[سېکوېنټونه، ثبوتونه، ټايپونه](textbooks/sequents-proofs-types)_ (_Sequents, Proofs, Types_): [د سکرين نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/spt-screen-ps.pdf)، [د چاپ نسخه (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/spt-print-ps.pdf)، [پوښ (PDF)](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/latest/download/spt-print-cover-ps.pdf)۔

## جوړول

دا زېرمتون د OpenLogic د ژباړو جوړښت تعقيبوي ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): دا زېرمتون د OpenLogic په `locale/ps` کښې کلون کړئ. LuaLaTeX او latexmk پکار دي. `latexmkrc` د LuaLaTeX انتخاب کوي او د PDF په نومونو کښې `-ps` ورزياتوي. د پښتو ليک دپاره د Amiri فونټ کارېږي چې په TeX Live او MiKTeX کښې شته (`amiri` بسته)؛ فونټونه او له ښي نه کيڼ لوري ته د ليکلو تنظيمات په `open-logic-fonts.sty` کښې دي.

```sh
git clone https://github.com/OpenLogicProject/OpenLogic
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/photos
git clone https://github.com/OpenLogicProject/portraits
cd ../locale
git clone https://github.com/KokunoYumeto/openlogic-ps-Arab-PK ps
cd ps
latexmk open-logic-complete
cd content/first-order-logic/completeness
latexmk -r ../../../latexmkrc completeness
```

وروستۍ دوه کرښې يو څپرکے جوړوي. هره برخه په همدې ډول جوړېدے شي.

*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/ps` of an OpenLogic checkout and run `latexmk` (LuaLaTeX) as above, on the complete text or on any section, chapter or part. It compiles with the version of OpenLogic that uses `cleveref` and with the one that uses `zref-clever`. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue.

## سمونونه

د `content/` د فايلونو د سمون دپاره د بدلون غوښتنه (*pull request*) واستوئ. د اصطلاحاتو دپاره [TERMS.tsv](TERMS.tsv) وګورئ او يوه *issue* پرانيزئ: «د X اصطلاح بايد Y وژباړل شي».

## د اصطلاحاتو قاموس

د دې ژباړې اصطلاحات په يوه قاموس (*glossary*) کښې راټول شوي دي؛ هر څوک ئې د نورو ژباړو دپاره کارولے شي: [TERMS.tsv](TERMS.tsv).

زمونږ ټول قاموسونه: [يو لفظ ولټوئ](https://kokunoyumeto.github.io/mathematical-glossaries/) · [د پښتو لفظونو ټول فهرستونه](https://github.com/KokunoYumeto/mathematical-glossaries/blob/main/languages/pashto.md) · [بشپړه ټولګه](https://github.com/KokunoYumeto/mathematical-glossaries)

## مننه او جواز

د انګرېزي متن ليکوالان د [Open Logic Project](https://openlogicproject.org/) ونډه‌وال دي. د هرې برخې سرچينه د `content/` په فايلونو کښې ښودل شوې ده.

ژباړه، بياکتنه او ليکدود د مصنوعي ځيرکتيا کار دے (د KokunoYumeto ټولګه)؛ هېڅ انسان ئې نۀ دي کتلي. د ۱–۳۱۱ واحدونو ژباړه GPT-5.6 Sol په OpenAI Codex کښې (reasoning effort ultra) کړې ده؛ د ۳۱۲–۶۰۸ واحدونو ژباړه GPT-6 Sol په OpenAI Codex کښې (reasoning effort ultra)؛ د ۶۰۹–۷۲۲ واحدونو ژباړه او د پخواني متن بياکتنه GPT-6.1 Sol په OpenAI Codex کښې (reasoning effort ultra). د ۲۰۲۶ کال د نومبر بدلونونه GPT-6 Astra (ChatGPT Pro mode) برابر کړي دي، او هماغه ماډل ژباړه له انګرېزي متن سره پرتله کړې او توپير لرونکې برخې ئې بېرته ورسره برابرې کړې دي. د انګرېزي متن `a699128f` بياکتنې ته لومړنے سمون Gemini 4 Neon (Google, effort extra high) چمتو کړے دے. د پخواني کار همغږي او کتنه Claude Opus 5.5 (Anthropic, effort max) کړې ده. د OpenLogic د ژباړو په جوړښت کښې اوسنۍ بڼه: Claude Opus 5.5 (Anthropic, effort max). پخوانۍ نسخې له يادښتونو او فايلونو سره د [archive/edition-2026-12](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/tree/archive/edition-2026-12) په څانګه او په [خپرونو](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases) کښې دي. د ۲۰۲۶ کال د ډسمبر په ۲۱مه Gemini 4 Neon (Google, effort extra high) ژباړه له انګرېزي متن (بياکتنه `0c87d6b9`) سره پرتله کړه او هغه سمونونه ئې ترې وايستل چې موږ د انګرېزي متن دپاره وړانديز کړي وو، نو ژباړه بيا د انګرېزي متن پسې ځي؛ Claude Opus 5.5 (Anthropic, effort max) دا وکتل او ورګډ ئې کړل۔ د ۲۰۲۶ کال د ډسمبر په ۲۲مه او ۲۳مه Claude Opus 5.5 (Anthropic, effort max) هر فايل د Richard Zach له انګرېزي متن (بياکتنه `e96cf52b`) سره جمله په جمله او فورمول په فورمول پرتله کړ او ولوست؛ هغه بدلونونه چې له دې کتنې راووتل په [records](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/tree/main/records) کښې ثبت دي. د ۲۰۲۶ کال د ډسمبر په ۲۳مه Claude Opus 5.5 (Anthropic, effort max) د اصطلاحاتو بڼې يو شان کړې: د انګرېزي د هرې مانا دپاره يوه بڼه، د هغې سرچينې سره چې بڼه ترې اخيستل شوې ده؛ دا هم په records کښې ثبت دي. بيا په همغه ورځ Claude Opus 5.5 (Anthropic, effort max) هغه #478، #471، #500 او #474 سمونونه ژباړې ته راوړل چې Richard Zach همدا اوس خپل متن ته ورګډ کړي وو (بياکتنه `1e06e297`)؛ د #474 فورمولونه يوه پروګرام ورلېږدول، او نوې جملې ئې Claude Opus 5.5 (Anthropic, effort xhigh) وژباړلې۔ د ۲۰۲۶ کال د ډسمبر په ۲۴مه Claude Opus 5.6 (Anthropic, effort max) هغه نومونه مغيره بڼې ته واړول چې جمله ئې غواړي، او د حوالو نومونه هم؛ دا هم په records کښې ثبت دي. د ۲۰۲۶ کال د ډسمبر په ۲۷مه Claude Opus 5.6 (Anthropic, effort high) هغه سمونونه ژباړې ته راوړل چې Richard Zach همدا اوس په خپل متن کښې کړي وو (بياکتنه `b7816c38`)؛ Claude Opus 5.6 (Anthropic, effort medium) هر يو ئې د انګرېزي متن سره پرتله کړ. د ۲۰۲۶ کال د ډسمبر په ۳۰مه GPT-6.2 Sol (OpenAI, reasoning effort max) په انګرېزي متن کښې وروستي بدلونونه، تر بياکتنې `f7981a64` پورې، وژباړل؛ GPT-6.3 Astra (OpenAI, reasoning effort max) هغه ژباړې ته راوړل او وکتل، او Claude Opus 5.6 (Anthropic, effort max) د انګرېزي متن سره پرتله کړل. د ۲۰۲۶ کال د ډسمبر په ۳۱مه Gemini 4 Carbon (Google, effort high) په انګرېزي متن کښې د هماغې ورځې بدلونونه، تر بياکتنې `38dc3088` پورې، وژباړل، او بل Gemini 4 Carbon هغه د انګرېزي متن سره پرتله کړل؛ Claude Opus 5.6 (Anthropic, effort max) هغه ژباړې ته راوړل، وکتل او د انګرېزي متن سره پرتله کړل. د ۲۰۲۷ کال د جنورۍ په ۲مه Claude Opus 5.6 (Anthropic, effort max) د ۱مې جنورۍ بدلونونه، تر بياکتنې `d156c9f9` پورې، وژباړل.

دا متن د [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) جواز لاندې خپرېږي. [انځورونه](https://github.com/OpenLogicProject/photos) خپل شرطونه لري چې د کتاب په پاې کښې د انځورونو د سرچينو په برخه کښې راغلي دي.

[نورې ژباړې](https://kokunoyumeto.github.io/OpenLogic-translations/)

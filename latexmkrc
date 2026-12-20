# د بشپړ متن، درسي کتابونو او برخو دپاره د latexmk تنظيمات
$pdf_mode = 4;

# د ژبې کوډ د PDF په نوم کښې ورزياتېږي: open-logic-complete-ps.pdf
$jobname = '%A-ps';

# د درسي کتابونو د اصطلاحاتو لست
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}

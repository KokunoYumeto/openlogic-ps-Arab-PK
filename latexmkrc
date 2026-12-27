# د بشپړ متن، درسي کتابونو او برخو دپاره د latexmk تنظيمات
$pdf_mode = 4;

# د ژبې کوډ د PDF په نوم کښې ورزياتېږي: open-logic-complete-ps.pdf
$jobname = '%A-ps';

# د درسي کتابونو د اصطلاحاتو لست
# Glossary: makeindex reads a copy of the .glo with the page numbers plain (right-to-left books write
# them as \babelsublr{N}); the group headings it writes get plain labels g1, g2, ..., because for a key
# outside ASCII it writes the first byte of the first letter (the index style does not print them)
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  open(my $in,'<:raw',"$base.glo") or return 1;
  my $t=do { local $/; <$in> }; close $in;
  $t =~ s/\\babelsublr\s*\{([0-9ivxlcdm]+)\}/$1/gi;
  open(my $out,'>:raw',"$base-plain.glo") or return 1; print $out $t; close $out;
  my $r=system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base-plain.glo");
  if (open(my $g,'<:raw',"$base.gls")) {
    my $s=do { local $/; <$g> }; close $g; my $n=0;
    $s =~ s/\\glsgroupheading\{[^}]*\}/'\\glsgroupheading{g'.(++$n).'}'/ge;
    open(my $o,'>:raw',"$base.gls") or return 1; print $o $s; close $o;
  }
  return $r;
}

# With biblatex, a text needs a few more passes than the default of 5
$max_repeat = 8;

# LuaTeX keeps the fonts it has read in a cache that all documents share, with one file for each font name. It
# writes that file anew when another translation brings its own copy of the same font (Arabic and Persian do);
# that is no reason to typeset this one again.
$hash_calc_ignore_pattern{'luc'} = '^';

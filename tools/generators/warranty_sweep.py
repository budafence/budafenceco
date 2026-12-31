import glob,re,sys
R=[
('What does your 5-year workmanship warranty cover?','What does your warranty cover?'),
('Our <strong>5-year workmanship warranty</strong> covers installation-related issues under normal use.','Every installation comes with <strong>up to a 10-year warranty</strong>, depending on the build you choose. Your written quote shows the exact warranty for your fence. It covers installation-related issues under normal use.'),
('Our 5-year workmanship warranty covers installation-related issues under normal use.','Every installation comes with up to a 10-year warranty, depending on the build you choose. Your written quote shows the exact warranty for your fence. It covers installation-related issues under normal use.'),
('<div class="trust-badge-text">5-Year Workmanship<br>Warranty</div>','<div class="trust-badge-text">Up to 10-Year<br>Warranty</div>'),
('<div class="trust-badge-text">5-Year Warranty</div>','<div class="trust-badge-text">Up to 10-Year Warranty</div>'),
('<div class="stat-num">5 Years</div><div class="stat-lbl">Workmanship Warranty</div>','<div class="stat-num">Up to 10 Years</div><div class="stat-lbl">Installation Warranty</div>'),
('<strong>5-Year Workmanship Warranty</strong> on every install','<strong>Up to a 10-Year Warranty</strong> on your installation'),
('We stand behind our fence installations with a 5-year workmanship warranty.','We stand behind our fence installations with up to a 10-year warranty, depending on the build you choose.'),
('5-Year Workmanship Warranty','Up to 10-Year Warranty'),
('5-Year Workmanship','Up to 10-Year Warranty'),
('back it with a 5-year workmanship warranty','back it with up to a 10-year warranty'),
('back the work with our 5-year workmanship warranty','back the work with up to a 10-year warranty'),
('back the work with a 5-year workmanship warranty','back the work with up to a 10-year warranty'),
('backs every fence installation with a 5-year workmanship warranty','backs every fence installation with up to a 10-year warranty'),
('back every fence with a 5-year workmanship warranty','back every fence with up to a 10-year warranty'),
('back every installation with a 5-year workmanship warranty','back every installation with up to a 10-year warranty'),
('every installation carries our 5-year workmanship warranty','every installation comes with up to a 10-year warranty'),
('Every installation carries a 5-year workmanship warranty','Every installation comes with up to a 10-year warranty'),
('every installation carries a 5-year workmanship warranty','every installation comes with up to a 10-year warranty'),
('every installation has a 5-year workmanship warranty','every installation comes with up to a 10-year warranty'),
('Every deck carries our 5-year workmanship warranty','Every deck comes with up to a 10-year warranty'),
('every deck carries our 5-year workmanship warranty','every deck comes with up to a 10-year warranty'),
('the same 5-year workmanship warranty','the same warranty of up to 10 years'),
('the same 5-year warranty','the same warranty of up to 10 years'),
('5-year workmanship guarantee','up to a 10-year warranty'),
('and a 5-year workmanship warranty','and up to a 10-year warranty'),
('with a 5-year workmanship warranty','with up to a 10-year warranty'),
(', 5-year workmanship warranty',', up to a 10-year warranty'),
(', 5-year warranty.',', up to 10-year warranty.'),
('5-year workmanship warranty','up to a 10-year warranty'),
]
n=0
files=sys.argv[1:]
for f in files:
    s=open(f).read(); o=s
    for a,b in R: s=s.replace(a,b)
    if s!=o: open(f,'w').write(s); n+=1
print(n,'files updated')

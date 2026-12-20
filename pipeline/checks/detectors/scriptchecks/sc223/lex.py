import re,hashlib,json,gzip,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
lexicon={
'hr':'''članak članka članku člankom članaka člancima stavka stavku stavkom stavaka zakona zakonu zakonom pravilnika pravilniku pravilnikom pravilnik odluke odlukom uredbe uredbom odredbe odredaba odredbama odredbi propisima propisane propisanih propisuje sukladno određuje utvrđuje utvrđenim utvrđenih zahtjev zahtjeva zahtjevu postupak postupka postupku postupkom postupanje nadležnog nadležnom nadležno nadležnosti ministarstvo ministarstva ministarstvu poslova upravnog upravno upravnog vijeća općinskog gradskog načelnik gradonačelnik predsjednik područje području područja zaštite zaštitu upravljanje upravljanja rješenje rješenja rješenjem djelatnosti obavljanje obavljanja obvezan obveze potrebno odnosno između prilikom najmanje primjenjuje primjenjuju primjene primjenu stupanja stupanjem snagu objave narodnim novinama službenom glasniku podataka podatke izvješće izvješća dokumentacije predstavnika predstavnici osoba osobe pravnih fizičkih jedinica samouprave odgovornosti mogućnosti nekretnina osiguranje osiguranja sredstava sredstva uvjete uvjetima posebnih posebnom temelju temeljem način načinom razdoblju razdoblja donosi godine godina mjeseci''',
'sl':'''člena členu členom zakona zakonu zakonom odstavka odstavku odstavkom odstavek odstavkih prejšnjega prejšnjem prejšnjim pravilnik pravilnika pravilniku pravilnikom odloka odloku odlokom uredbe uredbo določbe določbami določene določenih določenega določeno predpisov predpisi skladu postopka postopku postopek odločbo odločbe odločba zahtevka zahteve zahtevo pristojni pristojnega pristojno pristojnost pristojnosti ministrstvo ministrstva ministrstvu občine občini občinski občinskega občinskem občinskemu občinskim občinska predsednik župan upravne upravljanje upravljanja upravljavec območje območja območju varstvo varstva varstvu izvajanje izvajanja izvajalec dejavnost dejavnosti opravljanje opravljanja obveznosti oziroma najmanj podatki podatkov podatke sredstva sredstev uradnem listu objavi veljati veljavnosti uveljavitve uveljavitvi uporablja uporabljajo uporablja pogoje pogoji pogojev zemljišča zemljišč nepremičnin dokumentacije poročilo poročila poslovanja odgovornosti zagotavljanje zavarovanja predstavniki predstavnikov posameznega pravice pravic Republike Slovenije''',
'el':'''άρθρου άρθρο άρθρων παράγραφος παραγράφου παράγραφο παραγράφων διατάξεις διατάξεων διάταξη νόμου σύμφωνα απόφαση απόφασης αποφάσεις αποφάσεων υπουργού υπουργείο υπουργείου υπουργική συμβουλίου συμβούλιο διοικητικού διοικητικό επιτροπής επιτροπή πρόεδρος προέδρου γραμματέα γραμματέας διεύθυνση διεύθυνσης γενικής γενικού αρμόδια αρμόδιο αρμοδιότητες αρμοδιότητα αρμόδιας υπηρεσίας υπηρεσιών υπηρεσίες υπηρεσία περίπτωση περιπτώσεις περιπτώσεων προβλέπεται προβλέπονται προβλεπόμενα ορίζεται ορίζονται καθορίζονται καθορίζεται παρούσας παρούσα παρόντος παρόντα εφαρμογή εφαρμογής έκδοση έκδοσης διαδικασία διαδικασίας διαδικασίες προϋποθέσεις προϋποθέσεων στοιχεία στοιχείων δημοσίευση δημοσίευσης εφημερίδα κυβερνήσεως ισχύος έναρξη δικαιώματα δικαιώματος υποχρεώσεις υποχρεωτικά προσωπικού προστασίας ασφάλειας λειτουργία λειτουργίας οργανισμού δημοσίου άλλων πρέπει μπορούν δύναται καθώς οποίος οποία οποίου οποίας μεταξύ παραπάνω ανωτέρω σχετικά σχετικές σχετική αντίστοιχα αντίστοιχη προθεσμία προθεσμίας ημερομηνία ημερομηνίας εργασίας εργασιών ανάπτυξης περιβάλλοντος εκπαίδευσης διαχείρισης συμμετοχή συμμετοχής δικαιολογητικά'''}
bad={};patterns={};words={};exclude=set()
accept=set("""dejanvosti dejvnosti djelanosti djelatnosi djelatnoti djelatnsoti djelatnsti dokumetnacije jeidnica ministarsva ministarsvo ministastvo ministrastvo ministrtvo minitarstvu mnistarstvo najmaje najmnje namanje namjanje nekrentina obaljanje obavlajnje obavljaja občinksega odgovonrosti odnono odnsno odosno odrebama odtavka odukom omočju opraljanje opravjanje opravljaja oredbama osguranje osigranja osiguraja osigurnja oziorma podruje podučju poručja potupak potupka pravilika pravilinka pravilnka pravinika pravinikom pravlinik pravlnika predsenik predsjenik prejšnejga primjenuje primjenuju propisma prpoisima prvilnika prvilnikom razdolju razoblja rješenjm sedstava sedstva skaldu služebnom slvoenije srdstva sredsta sredsva srestva stakvu stuanjem suklado temljem temlju upavljanja utvđuje uvrđenim uvrđuje veljavnosi zaknom zatjev zemjišča zhtjev čalnka čankom αποάσεις δημοσίεσης διαδικασες δικαιώμτα διοκητικού επιροπή παραγράου παροσας περβάλλοντος πράγραφο προβλέποται προεσμία σμβουλίου σύμωνα""".split())
for l,line in lexicon.items():
 good=set(line.lower().split());d={};amb=set()
 for w in sorted(good):
  if len(w)<6:continue
  for j in range(1,len(w)-1):
   for z,n in [(w[:j]+w[j+1]+w[j]+w[j+2:],110),(w[:j]+w[j+1:],85)]:
    if z in good or z in exclude or len(z)<6:continue
    if z in d and d[z][0]!=w:amb.add(z)
    d[z]=(w,n)
 bad[l]={k:v for k,v in d.items() if k not in amb}
 patterns[l]=re.compile(r"\b\w{6,}\b")
 words[l]=sorted({k[:3] for k in bad[l]})
def matches(t,l):
 return [(*m.span(),bad[l][m[0].lower()][1]) for m in patterns[l].finditer(t) if m[0].lower() in accept and m[0][1:].islower() and m[0].lower() in bad[l]]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(line);l={'gr':'el','si':'sl','hr':'hr'}[u[:2]]
  for x,y,n in matches(t,l):
   z=t[x:y];freq[z.lower()]+=1
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 print(len(hits),len(freq),freq.most_common(10));json.dump(hits,open('hits.json','w'))

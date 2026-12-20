import re,json,hashlib,collections,gzip
sha=lambda z:hashlib.sha256(z.encode()).hexdigest()
lex='''pemerintah pemerintahan presiden republik indonesia menteri kementerian peraturan perundangan undangan pengganti keputusan ketentuan ditetapkan ditentukan menetapkan penetapan sebagaimana dimaksud berdasarkan berlakunya berlaku dalam tentang melaksanakan pelaksanaan dilaksanakan pelaksana penyelenggaraan menyelenggarakan diselenggarakan penyelenggara pengawasan pengendalian pengelolaan pembangunan pengembangan pembentukan perubahan masyarakat masyarakatnya lingkungan kesehatan pertanian pekerjaan pendidikan kebudayaan pertahanan keamanan nasional negara daerah provinsi kabupaten kecamatan perencanaan pelayanan perizinan perjanjian kerjasama persetujuan persyaratan kegiatan kewajiban kewenangan mempunyai merupakan tersebut terhadap dengan untuk diberikan dilakukan diatur sesuai secara melalui mengenai menurut kepada apabila setiap lainnya karena antara sebagai bersama setelah sebelum berikut paling lambat paling sedikit dapat harus tanggung jawab kepada berdasarkan berkaitan dilakukan melakukan memberikan diperlukan memperhatikan mempertimbangkan memperhatikan mempergunakan digunakan terdiri menjadi berlaku hubungan organisasi administrasi administrasi kepegawaian keanggotaan kedudukan susunan fungsi sekretariat direktorat jenderal kepala lembaga badan dewan anggota bidang sumber daya manusia wilayah kesatuan perwakilan gubernur walikota bupati pejabat pegawai perorangan perusahaan usaha kepentingan umum terdapat termasuk menetapkan mengatur perlindungan pemanfaatan pemeliharaan penyelesaian pembinaan peningkatan pengadaan perhubungan industri perdagangan teknologi penelitian informasi peraturan lampiran bagian merupakan terpisahkan diundangkan pengundangan diubah mulai tanggal lembaran tambahan tahun nomor pasal ayat huruf memuat tersebut dimaksudkan penjelasan dicabut dinyatakan bertanggung bersangkutan pengangkatan pemberhentian pengaturan'''.split()
lex=sorted(set(w for w in lex if len(w)>=7))
fix={w[:i]+w[i:i+2][::-1]+w[i+2:]:w for w in lex for i in range(len(w)-1) if w[i]!=w[i+1]}
fix.pop("pelaksaan") # could also be a dropped syllable of pelaksanaan
assert not set(lex)&fix.keys()
pat=re.compile(r'(?<![\w-])[A-Za-z]{7,25}(?![\w-])')
def matches(t,l):
 out=[]
 if l!='id':return out
 for m in pat.finditer(t):
  z=m[0].lower();base=fix.get(z)
  if not base or re.search(r'-\s*$',t[:m.start()]):continue
  out.append((m.start(),m.end(),100 if re.search(r'\b'+base+r'\b',t,re.I) else 80 if len(z)>=9 else 65))
 return out
if __name__=='__main__':
 hits=[];c=collections.Counter();cnt=collections.Counter()
 for line in gzip.open('b.gz'):
  p,u,h,a,i,t,l=json.loads(line);c.update(m[0].lower() for m in pat.finditer(t));cnt[p,l]+=1
  mm=matches(t,l)
  if len(mm)!=1:continue
  x,y,n=mm[0];z=t[x:y]
  if t.count(z)==1 and not re.search(r'([a-z])\1\1',t[max(0,x-120):x]+t[y:y+120],re.I):hits.append([p,u,h,a,i,sha(t),x,y,n,z])
 hits=[x for x in hits if c[x[-1].lower()]<=6 and c[fix[x[-1].lower()]]>=50]
 print(cnt,len(hits),collections.Counter(x[-1] for x in hits).most_common(12));json.dump(hits,open('hits.json','w'))

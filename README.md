# Məhsul axtarışı və çeşidləmə

**Yusif Fətullayev · KOM25A**<br>
Qarabağ Universiteti, Mühəndislik fakültəsi, Kompüter mühəndisliyi<br>
Verilənlərin strukturu və alqoritmlər I · Şamil Hümbətov<br>
Fərdi tətbiqi portfolio və mini-case · Variant B

[AI istifadəsi və promptlar](#süni-intellektdən-istifadə) · [Video dərslər](#əlavə-video-dərslər) · [Ölçmə nəticələri](results/times.csv)

Mağazada siçan və qulaqlıq eyni qiymətə, 25 manata satılır. Siçanın reytinqi 4,9, qulaqlığın isə 4,6-dır. Siyahıda əvvəl siçan gəlir. Qiymətə görə çeşidləyəndə bu iki məhsulun yeri dəyişməməlidir. Buna görə testlərdə həm məhsulların sırası, həm də çeşidləmə vaxtı yoxlanıldı.

## Proqramı necə işə salmaq olar?

Python 3.12 ilə yoxlanılıb. Əsas proqram və testlər üçün əlavə kitabxana lazım deyil. Son iki əmr qrafik üçündür. Ölçməni təkrarlayanda CSV və qrafik yenilənir. İcra vaxtı kompüterin yükündən asılı olaraq dəyişə bilər.

```bash
python shop.py
python -m unittest -v
python benchmark.py
python -m pip install matplotlib
python plot.py
```

[shop.py](shop.py) faylında qiymətlər qəpiklə saxlanır. Məsələn, 25 manat 2500 kimi yazılır. Bu yolla qəpikləri müqayisə edəndə yuvarlaqlaşdırma problemi yaranmır. Nümunədə 8–25 manat aralığında olan məhsullar ekrana çıxır.

```text
Kabel        8.00 AZN   4.3
Siçan       25.00 AZN   4.9
Qulaqlıq    25.00 AZN   4.6
```

Yalnız 25 manatlıq məhsulları görmək üçün `python shop.py 2500 2500` yazmaq kifayətdir.

## Semestr üzrə portfolio

| Mövzu | Nümunə | Nəticə |
|---|---|---|
| [Bağlı siyahı](portfolio/linkedlist.py) | Lab 1. 10, 20, 30, 40 siyahısından 20-ni silib siyahını tərsinə çeviririk. | 40 → 30 → 10 |
| [Növbə](portfolio/queue_lab.py) | Lab 3. Dayanacağa Aydın (20), Sona (65), Əli (69) gəlir. | Sona → Əli → Aydın |
| [Həş cədvəli](portfolio/catalog.py) | Lab 4. Üç xanalı cədvəldə 101 və 104 eyni xanaya düşür. | 104 açarı ilə “Dəli Kür” tapılır. |
| [İkili axtarış ağacı](portfolio/bst.py) | Əlavə çalışma. 8, 3, 10, 6 ağacında 6 və 7 axtarılır. | 6 var, 7 yoxdur. |
| [Rekursiya və çeşidləmə](shop.py) | Merge Sort siyahını bir element qalana qədər bölür. | [25, 25, 8] → [8, 25, 25] |

Bağlı siyahının kodu [ilk laboratoriya işimdən](https://github.com/yuskafv/VSA1-Lab1-LinkedList/blob/fb68ff9ee76ac321926e457728be5470e3175f3a/src/linkedlist.py) götürülüb. Növbə nümunəsi Flowgorithm tapşırığının, kitab kataloqu isə qrup şəklində hazırladığımız C# laboratoriyasının zəncirləmə hissəsinin Python variantıdır. Hər nümunəni ayrıca işə salmaq olur, məsələn, `python portfolio/catalog.py`.

Bağlı siyahının əvvəlinə düyün əlavə etmək Θ(1) vaxt aparır. Son düyünə ayrıca istinad saxlanmadığı üçün sona əlavə etmək Θ(n) çəkir. Növbəyə əlavə etmək amortizasiya olunmuş Θ(1) vaxt aparır. Növbədə 65 yaş və yuxarı sərnişinlər birinci minirlər. Hər qrup öz daxilində FIFO qaydasını saxlayır. Siyahının əvvəlindən çıxaranda qalan elementlər sürüşdüyü üçün bu əməliyyat Θ(n) vaxt aparır.

Kataloqda açarın hər simvolu üçün əvvəlki nəticə 37-yə vurulur, simvolun kodu əlavə edilir və cədvəlin ölçüsünə bölünmədən qalıq götürülür. Eyni xanaya düşən kitabları ayırmaq üçün açarın özünü də yoxlayırıq. Sabit uzunluqlu açar və aşağı yük üçün orta axtarış Θ(1), bütün kitablar eyni xanaya düşəndə ən pis hal Θ(n) olur.

Ağacda 6-nı tapmaq üçün 8-dən sola, 3-dən sağa keçirik. Axtarış ən çox ağacın hündürlüyü qədər addım aparır. Balanslı ağacda bu O(log n), ardıcıl artan açarlar daxil ediləndə O(n) olur.

### Portfolio əməliyyatlarının mürəkkəbliyi

Burada n strukturda saxlanan elementlərin sayıdır. Həş cədvəli üçün açarın uzunluğu sabit qəbul edilir. Yaddaş sütunu əməliyyatın istifadə etdiyi əlavə yeri göstərir.

| Əməliyyat | Ən yaxşı hal | Ən pis hal | Əlavə yaddaş |
|---|---|---|---|
| Bağlı siyahıda axtarış və ilk uyğun düyünün silinməsi | Θ(1) | Θ(n) | Θ(1) |
| Siyahını tərsinə çevirmək və ya bütün düyünləri çap etmək | Θ(n) | Θ(n) | Θ(1) |
| Növbəyə əlavə etmək | Θ(1) | Θ(n), daxili massiv böyüyəndə | Amortizasiya üzrə Θ(1) |
| Dolu növbənin ilk elementini çıxarmaq | Θ(n) | Θ(n) | Θ(1) |
| Kataloqda axtarış və ya kitab əlavə etmək | Θ(1) | Θ(n) | Amortizasiya üzrə Θ(1) |
| Ağacda axtarış və ya açar əlavə etmək | Θ(1) | Θ(n) | Θ(1) |

## Qiymətə görə çeşidləmə

[25, 25, 8] qiymətlərinə baxanda ilk iki məhsulu ayırmaq olmur. Ona görə [testdə](test_project.py) məhsulların ID-ləri də müqayisə edilir.

| Alqoritm | Çeşidləmədən sonra | İlk iki məhsulun sırası qorundu? |
|---|---|---|
| Insertion Sort | Kabel, siçan, qulaqlıq | Bəli |
| Merge Sort | Kabel, siçan, qulaqlıq | Bəli |
| Quick Sort | Kabel, qulaqlıq, siçan | Xeyr |

Insertion Sort yalnız daha baha məhsulları sağa sürüşdürür. Merge Sort iki hissəni birləşdirəndə qiymətlər bərabər olsa, soldakı məhsulu götürür. Quick Sort isə ortadakı qiyməti dayaq seçir. İlk yerdəki siçanla sonuncu kabelin yerini dəyişəndə qulaqlıq siçandan qabağa keçir.

Bu səbəbdən mağaza üçün **Merge Sort** seçdim. Girişdə məhsulların artıq reytinqə görə düzüldüyü qəbul edilir. Stabil çeşidləmə həmin sıranı eyni qiymət daxilində saxlayır.

### Qiymət intervalı

Hər sorğuda siyahını başdan oxumaq olar. Bir dəfə çeşidləyib çoxlu sorğu verəndə isə ikili axtarış sərfəlidir. `lower_bound` qiyməti aşağı sərhəddən kiçik olmayan ilk məhsulun indeksini tapır. Sonra qiymət yuxarı sərhədi keçənə qədər məhsullar nəticəyə əlavə olunur. Beləliklə, 25–25 manat sorğusunda hər iki məhsul tapılır.

Məsələn, 10–30 manat aralığını axtaranda siyahıda 10 manatlıq məhsul yoxdur. Buna baxmayaraq, axtarış düzgün işləyir.

| Addım | Yoxlanılan qiymət | Qərar |
|---|---|---|
| 1 | 2-ci indeksdə 25 manat | 10-dan böyükdür. Daha solda uyğun məhsul ola bilər. |
| 2 | 1-ci indeksdə 25 manat | Axtarışı sola davam etdiririk. |
| 3 | 0-cı indeksdə 8 manat | 10-dan kiçikdir. İlk uyğun indeks 1-dir. |

1-ci indeksdən başlayaraq hər iki 25 manatlıq məhsulu götürürük. 49 manat yuxarı sərhədi keçdiyi üçün dayanırıq. Bu nümunəni `python shop.py 1000 3000` əmri ilə yoxlamaq olar.

## Vaxt və yaddaş

Burada n məhsulların, k isə sorğuya uyğun gələn məhsulların sayıdır. O yuxarı, Ω aşağı sərhədi göstərir. Hər iki sərhəd eyni böyümə sürətini verəndə Θ yazılır. Məsələn, Merge Sort üçün həm O(n log n), həm də Ω(n log n) doğrudur.

| Əməliyyat | Ən yaxşı | Orta | Ən pis | Əlavə yaddaş |
|---|---|---|---|---|
| Insertion Sort | Θ(n) | Θ(n²) | Θ(n²) | Θ(1) |
| Merge Sort | Θ(n log n) | Θ(n log n) | Θ(n log n) | Θ(n) |
| Quick Sort | Θ(n log n) | Θ(n log n) | Θ(n²) | O(log n) |
| İlk uyğun indeks | Θ(log n) | Θ(log n) | Θ(log n) | Θ(1) |
| İnterval üzrə axtarış | Θ(log n), k = 0 | Θ(log n + E[k]) | Θ(n), k = n | O(k + 1) |

E[k] bir sorğuda gözlənilən orta nəticə sayıdır. Məsələn, yalnız bir neçə məhsul qaytaran sorğuda vaxtın əsas hissəsi ilk indeksin axtarışına gedir.

Insertion Sort-da tərs sıralanmış fərqli qiymətlər üçün sürüşdürmələrin sayı 1 + 2 + ... + (n − 1) olur. Merge Sort-da hər bölünmə səviyyəsində ümumilikdə n element birləşdirilir. Quick Sort-da hissələr çox qeyri-bərabər alınsa, vaxt kvadratik ola bilər. Kodda kiçik hissə rekursiya ilə, böyük hissə dövrlə emal olunur. Bu, çağırışların dərinliyini məhdudlaşdırır.

## Testlər

[17 test](test_project.py) keçdi. Beş test portfolio nümunələrini, doqquz test mağaza funksiyalarını, üç test isə proqramın terminaldan işə salınmasını yoxlayır.

| Giriş | Gözlənilən və alınan nəticə |
|---|---|
| Boş siyahı | Çeşidləmədən sonra siyahı boş qalır, axtarış boş siyahı qaytarır |
| [7] | [7] |
| [25, 25, 8] | Qiymətlər artan sıradadır, Quick Sort-da bərabər qiymətli ID-lər yer dəyişir |
| [1, 0, 1] | [0, 1, 1] |
| −1 | Məhsul yaradılarkən ValueError yaranır |
| [1, 2, 3] | Sıra dəyişmir |
| [3, 2, 1] | [1, 2, 3] |
| [4, 7, 1, 3, 4] | [1, 3, 4, 4, 7] |
| [1, 2, 2, 4, 7] daxilində 2–4 | [2, 2, 4]. Tərs və siyahıdan kənar intervallarda nəticə boşdur. |
| Terminalda `2500 2500` | Əvvəl siçan, sonra qulaqlıq göstərilir. |
| Terminalda `801 2499` | “Bu aralıqda məhsul yoxdur.” mesajı görünür. |
| Terminalda `-1 5` və ya `5 4` | Proqram səhv mesajı verir və 2 kodu ilə dayanır. |
| Ağaca 0-dan 1499-a qədər açarların ardıcıl əlavə edilməsi | 1499 tapılır, 1500 tapılmır. |

## Ölçmələr

Dörd ölçü, üç giriş sırası və üç alqoritm üçün hər sınaq üç dəfə aparılıb. Bu, cəmi **108 çeşidləmə** edir. Təsadüfi qiymətlər üçün `Random(25)` istifadə olunub. Artan və azalan girişlərdə hər qiymət beş dəfə təkrarlanır. Beləliklə, əvvəlcədən sıralanmış siyahıda da stabilliyi yoxlamaq olur.

[benchmark.py](benchmark.py) hər üsula eyni siyahının surətini verir. Vaxt `perf_counter_ns` ilə ölçülür. Siyahının hazırlanması, surətinin çıxarılması və nəticənin yoxlanması vaxta daxil deyil. Hər sınaq üç dəfə təkrarlandı. Cədvəldə orta müddət millisaniyə ilə göstərilib. Mühit Windows 11, Python 3.12.8 idi.

| Giriş | n | Insertion Sort | Merge Sort | Quick Sort |
|---|---:|---:|---:|---:|
| Təsadüfi | 100 | 0,251 | 0,080 | 0,049 |
| Artan | 100 | 0,006 | 0,071 | 0,034 |
| Azalan | 100 | 0,252 | 0,069 | 0,036 |
| Təsadüfi | 1000 | 14,215 | 1,252 | 0,774 |
| Artan | 1000 | 0,168 | 1,925 | 0,687 |
| Azalan | 1000 | 27,313 | 0,880 | 0,465 |
| Təsadüfi | 5000 | 377,104 | 6,597 | 4,288 |
| Artan | 5000 | 0,363 | 5,492 | 2,607 |
| Azalan | 5000 | 722,031 | 5,763 | 2,534 |
| Təsadüfi | 10000 | 1523,571 | 14,217 | 9,297 |
| Artan | 10000 | 0,721 | 12,176 | 5,858 |
| Azalan | 10000 | 2982,354 | 11,326 | 6,095 |

![Məhsul sayı artdıqca üç alqoritmin icra vaxtı](results/times.png)

Şaquli ox loqarifmikdir. Bir pillə yuxarı qalxmaq vaxtın 10 dəfə artması deməkdir. [CSV faylında](results/times.csv) hər üç ölçmə var. Son sütun üç sınaqdan neçəsində bərabər qiymətli məhsulların sırasının qorunduğunu göstərir. Insertion Sort və Merge Sort 36 sınağın hamısında sıranı saxladı. Quick Sort bu girişlərin hər birində ən azı bir cütün sırasını dəyişdi.

10 000 məhsul artan sıra ilə veriləndə Insertion Sort cəmi 0,72 ms çəkdi. Azalan sırada eyni sayda məhsul üçün vaxt 2,98 saniyəyə çatdı. Səbəb ilk halda məhsulların artıq öz yerində olmasıdır. Təsadüfi girişdə 5 000-dən 10 000-ə keçəndə Insertion Sort-un müddəti təxminən dörd dəfə, Merge Sort-un müddəti isə iki dəfədən bir az çox artdı.

Qrafiki yeniləmək üçün ölçmədən sonra `python -m pip install matplotlib` və `python plot.py` əmrlərini işlətmək olar.

## Nəticə

10 000 təsadüfi məhsulda Quick Sort orta hesabla 9,30 ms, Merge Sort isə 14,22 ms çəkdi. Quick Sort təxminən 4,92 ms vaxt qazandırdı, amma üç təkrarın hər birində eyni qiymətli məhsulların sırasını dəyişdi. Mağaza üçün bu fərq vacibdir. Müştəri qiymət filtrini seçəndə eyni qiymətə olan məhsullar əvvəlki reytinq sırasını saxlamalıdır.

Ona görə proqramda siyahı Merge Sort ilə sıralanır. Qiymətlər dəyişmədikcə həmin siyahı üzərində müxtəlif intervalları yenidən çeşidləmə aparmadan axtarmaq olar.

## Texniki refleksiya

Əlavə sınaqda ağaca 1 500 açarı artan sıra ilə daxil edəndə `RecursionError` yarandı. Hər yeni açar sağ budağa düşdüyü üçün ağac zəncir kimi uzanırdı. `insert` funksiyasında rekursiya dövrlə əvəz olundu. İndi eyni test keçir, amma ağac balanslaşdırılmadığı üçün bir əlavəetmə hələ də Θ(n) vaxt apara bilər.

Windows-da çıxış kanalı CP1252 kodlaşdırmasından istifadə edəndə bəzi Azərbaycan hərfləri `UnicodeEncodeError` yaradırdı. Terminal çıxışı üçün UTF-8 seçildi. Testlər proqramı ayrıca prosesdə işə salıb həm nəticəni, həm də səhv mesajını yoxlayır.

Ən asan gözdən qaçan səhv eyni qiymətli məhsullarla bağlı idi. Testdə təkcə qiymətlərə baxsaydıq, hər üç üsul düzgün görünərdi. ID-ləri də yoxlayanda Quick Sort-un niyə uyğun olmadığı aydın oldu. Digər məhdudiyyət Merge Sort-da siyahının hissələrə köçürülməsidir.

10 milyondan çox məhsul üçün əvvəlcə bir köməkçi massiv ayırıb bütün birləşdirmələrdə ondan istifadə edərdim. Məlumat operativ yaddaşa sığmasa, hissələri ayrıca çeşidləyib diskə yazardım. Sonra hissələri birləşdirərkən bərabər qiymətlər üçün ilkin sıra nömrəsini də nəzərə alardım. Bu ölçüdə sınaq aparılmayıb.

## Süni intellektdən istifadə

Codex-dən istifadə etdiyim mərhələlər və sorğuların qısa məzmunu aşağıda verilib.

| Mərhələ | Sorğunun məzmunu | Görülən iş |
|---|---|---|
| Planlaşdırma | Tapşırığın tələblərini ayır və iş planı qur. | Portfolio mövzuları və Variant B üçün görüləcək işlər müəyyənləşdirildi. |
| Proqramlaşdırma və hesabat | Əvvəlki laboratoriyaları nəzərə alaraq layihəni Python-da hazırla və ikinci kurs səviyyəsində izah et. | Codex mağaza proqramını, növbə, kataloq və ağac nümunələrini, testləri, ölçmə və qrafik kodunu, hesabatı hazırladı. Bağlı siyahının alqoritmi Lab 1 işimdəndir. |
| Yoxlama və düzəliş | Kodu işə sal, səhvləri tap və tapşırıqda çatışmayan hissələri tamamla. | Codex testləri və ölçmələri işə saldı, ağaca əlavəetməni və mətn çıxışını düzəltdi, dörd yeni testlə nəticəni yoxladı. |

### Nümunə promptlar

Aşağıdakı 30 prompt layihə hazırlandıqdan sonra mövzuları məşq etmək üçün tərtib olunub.

#### Mağaza və məhsullar

1. Python-da kiçik bir mağaza proqramı yazıram. Məhsulun ID-si, adı, qiyməti və reytinqi olsun. Bunun üçün sadə bir `Product` sinfi necə yaza bilərəm?
2. Qiyməti qəpiklə saxlamaq istəyirəm. Elə et ki, 0 qəbul olunsun, mənfi qiymət yazanda isə `ValueError` çıxsın.
3. Siçan və qulaqlıq 25 manat, kabel 8 manat, klaviatura 49 manatdır. Bu məhsullardan reytinqi yüksək olanın əvvəl gəldiyi bir siyahı düzəlt. Siçanın reytinqi 4.9, qulaqlığınkı 4.6 olsun.

#### Qiymətə görə sıralama

4. Hazır `sort()` və `sorted()` funksiyalarından istifadə etmədən məhsulları ucuzdan bahaya necə düzə bilərəm? Əvvəlcə Insertion Sort ilə yaz.
5. Kabel 8 manatdır, amma siyahıda üçüncüdür. Insertion Sort onu birinci yerə gətirəndə hansı məhsullar sağa sürüşür? Dövrün hər addımını göstər.
6. İstəyirəm ki, qiymətə görə sıralayandan sonra siçan yenə qulaqlıqdan əvvəl gəlsin. Kodumda `>=` yazmışam. Bu şərti necə düzəldim?
7. İndi həmin siyahı üçün Merge Sort yazmağa kömək et. Əvvəlcə siyahını iki yerə bölən hissəni yaz və rekursiyanın harada dayandığını izah et.
8. İki sıralanmış hissəni birləşdirən kodu da əlavə et. Solda siçan, sağda qulaqlıq olsa, qiymətləri eyni olanda əvvəl soldakını götür.
9. Müqayisə üçün Quick Sort da yazaq. Ortadakı məhsulun qiymətini dayaq kimi seç. Soldan və sağdan başlayan iki indeksin necə hərəkət etdiyini göstər.
10. Quick Sort-da hər iki hissə üçün funksiyanı yenidən çağırıram. Kodu necə dəyişə bilərəm ki, yalnız kiçik hissə üçün rekursiya işləsin, böyük hissə isə dövrlə davam etsin?

#### Qiymət filtri

11. Sıralanmış qiymətlər `[800, 2500, 2500, 4900]` şəklindədir. İkili axtarışla birinci 2500-ün indeksini necə tapım? Funksiya məhsul siyahısı ilə işləsin.
12. Ən aşağı qiymət kimi 1000 yazanda siyahıda bu qiymət yoxdur. `lower_bound` funksiyasını elə yaz ki, 1000-dən baha olan ilk məhsulun indeksini qaytarsın. Belə məhsul da yoxdursa, nə qaytarmalıdır?
13. `lower_bound` funksiyasından istifadə edib `price_range` yaz. 800 və 2500 versəm, kabel, siçan və qulaqlıq nəticədə görünsün. Hər iki sərhədi nəzərə al.
14. Proqramı `python shop.py 800 2500` əmri ilə işlətmək istəyirəm. Bu iki ədədi terminaldan necə oxuyum? Birinci ədəd mənfidirsə və ya ikincidən böyükdürsə, səhv mesajı göstər.
15. Tapılan məhsulların adını, qiymətini və reytinqini ayrı sütunlarda çap et. 2500 qəpik ekranda `25.00 AZN` kimi görünsün. Heç nə tapılmasa, bunu da yaz.

#### Laboratoriya tapşırıqları

16. Lab 1-də yazdığım bağlı siyahının kodunu göndərirəm. `reverse` funksiyasını üç düyün üzərində izah et. Hər addımda növbəti düyünü harada saxladığımı göstər.
17. Avtobusa əvvəlcə yaşı 65 və daha çox olanlar minməlidir. Hər qrupda kim tez gəlibsə, o da tez minsin. Bunu iki növbə ilə Python-da necə yazım?
18. Kitabları ISBN-ə görə tapmaq üçün sadə həş cədvəli yaz. İki kitab eyni xanaya düşəndə hər ikisini orada saxla və axtarışın necə işlədiyini göstər.
19. İkili axtarış ağacına 8, 3 və 10 əlavə etmək, sonra 3-ü axtarmaq istəyirəm. `insert` və `contains` funksiyalarını yaz və hansı düyünlərə baxıldığını göstər.

#### Testlər və vaxt ölçmələri

20. `unittest` ilə hər üç sıralama funksiyasını necə yoxlayım? Boş siyahı, tək məhsul, artan və azalan qiymətlər üçün testlər yaz.
21. Qiymətlər düz sıralansa da, eyni qiymətli iki məhsul yerini dəyişə bilər. Bunu məhsulların ID-ləri ilə yoxlayan test yaz. Hər üç üsulun nəticəsini müqayisə et.
22. Vaxt ölçmək üçün 100, 1000, 5000 və 10000 məhsuldan ibarət siyahılar yarat. Hər ölçü üçün qiymətlər bir dəfə təsadüfi, bir dəfə artan, bir dəfə də azalan sırada olsun. Bəzi qiymətlər təkrarlansın.
23. Hər alqoritmi eyni siyahının ayrıca surətində üç dəfə işə sal. `perf_counter_ns()` ilə yalnız sıralama vaxtını ölç. Nəticəni millisaniyəyə necə çevirim?
24. Üç ölçməni və onların ortasını `results/times.csv` faylına yaz. Eyni qiymətli məhsulların ilkin sırasının neçə sınaqda qorunduğunu da ayrıca sütunda göstər.
25. CSV faylını oxuyub `matplotlib` ilə hər giriş sırası üçün ayrıca qrafik çək. Üfüqi oxda məhsul sayı, şaquli oxda orta vaxt olsun. Vaxtlar çox fərqləndiyi üçün loqarifmik miqyasdan istifadə et və şəkli `results/times.png` kimi saxla.

#### Kodun yoxlanması və yekun düzəlişlər

26. Layihədəki faylları birlikdə yoxla. `benchmark.py` və `test_project.py` birbaşa `shop.py`-dəki funksiyalardan istifadə etsin. `shop.py` faylını import edəndə mağaza nümunəsi ekrana çıxmasın.
27. Kodu səliqəyə sal. Təkrarlanan hissələri ayrıca funksiyalara çıxar, qarışıq dəyişən adlarını aydınlaşdır. Yalnız başa düşülməsi çətin olan yerlərə qısa şərh yaz. Dəyişiklikdən əvvəl və sonra testləri işə sal ki, nəticələri müqayisə edək.
28. Qiymət filtrində səhv olub-olmadığını yoxla. Məsələn, `python shop.py 2500 2500` yazanda həm siçan, həm də qulaqlıq görünməlidir. Sərhədləri tərsinə verəndə və aralıqda məhsul olmayanda nə baş verdiyini də yoxla.
29. Səhv tapsan, əvvəlcə onu təkrarlayan test yaz. Sonra səhvin səbəbini sadə dillə izah et, kodu düzəlt və bütün testləri yenidən işə sal. Hansı testin əvvəl uğursuz olduğunu və düzəlişdən sonra necə nəticə verdiyini göstər.
30. Layihəni ilk dəfə açan biri kimi README-dəki əmrləri ardıcıllıqla işə sal. `benchmark.py`-nin yaratdığı CSV faylını `plot.py` oxuya bilirmi? Qrafikdəki rəqəmləri və hesabatdakı nəticələri eyni ölçmələrlə tutuşdur. Çatışmayan addımları və işləməyən keçidləri düzəlt.

## Əlavə video dərslər

Dərslər ingilis dilindədir. Bəzi videolarda kod başqa dildə yazılıb. Müqayisə üçün hər mövzunun qarşısında layihədəki uyğun hissə göstərilib.

| YouTube dərsi | Kanal | Layihədə nəyə baxmaq olar? |
|---|---|---|
| [Insertion Sort](https://www.youtube.com/watch?v=8mJ-OhcfpYg) | Bro Code | [Sürüşdürmə şərti](shop.py) |
| [Merge Sort](https://www.youtube.com/watch?v=TzeBrDU-JaY) | mycodeschool | [İki hissənin birləşdirilməsi](shop.py) |
| [Quick Sort](https://www.youtube.com/watch?v=COk73cpQbFQ) | mycodeschool | [Dayaq qiyməti və bölgü](shop.py) |
| [İkili axtarışda ilk və son mövqe](https://www.youtube.com/watch?v=OE7wUUpJw6I) | mycodeschool | [İlk uyğun qiymətin tapılması](shop.py) |
| [Bağlı siyahı](https://www.youtube.com/watch?v=NobHlGUjV3g) | mycodeschool | [Düyünlər arasındakı əlaqə](portfolio/linkedlist.py) |
| [Növbə](https://www.youtube.com/watch?v=XuCbpw6Bj1U) | mycodeschool | [Sərnişinlərin minmə sırası](portfolio/queue_lab.py) |
| [Həş cədvəlləri](https://www.youtube.com/watch?v=nvzVHwrrub0) | CS50 | [Eyni xanaya düşən kitablar](portfolio/catalog.py) |
| [İkili axtarış ağacı](https://www.youtube.com/watch?v=pYT9F8_LFTM) | mycodeschool | [Ağacda açar axtarışı](portfolio/bst.py) |

# Məhsul axtarışı və çeşidləmə

**Yusif Fətullayev · KOM25A**<br>
Qarabağ Universiteti, Mühəndislik fakültəsi, Kompüter mühəndisliyi<br>
Verilənlərin strukturu və alqoritmlər I · Şamil Hümbətov<br>
Fərdi tətbiqi portfolio və mini-case · Variant B

[25 nümunə sual](#ai-üçün-25-nümunə-sual) · [Video dərslər](#əlavə-video-dərslər) · [Ölçmə nəticələri](results/times.csv)

Mağazada siçan və qulaqlıq eyni qiymətə, 25 manata satılır. Siçanın reytinqi 4,9, qulaqlığın isə 4,6-dır. Siyahıda əvvəl siçan gəlir. Qiymətə görə çeşidləyəndə bu iki məhsulun yeri dəyişməməlidir. Buna görə testlərdə həm məhsulların sırası, həm də çeşidləmə vaxtı yoxlanıldı.

## Proqramı necə işə salmaq olar?

Python 3.12 ilə yoxlanılıb. Əsas proqram və testlər üçün əlavə kitabxana lazım deyil.

```bash
python shop.py
python -m unittest -v
python benchmark.py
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

[13 test](test_project.py) keçdi. Dördü portfolio nümunələrini, doqquzu mağaza proqramını yoxlayır.

| Giriş | Gözlənilən və alınan nəticə |
|---|---|
| Boş siyahı | Çeşidləmə və axtarış boş siyahı qaytarır |
| [7] | [7] |
| [25, 25, 8] | Qiymətlər artan sıradadır, Quick Sort-da bərabər qiymətli ID-lər yer dəyişir |
| [1, 0, 1] | [0, 1, 1] |
| −1 | Məhsul yaradılarkən ValueError yaranır |
| [1, 2, 3] | Sıra dəyişmir |
| [3, 2, 1] | [1, 2, 3] |
| [4, 7, 1, 3, 4] | [1, 3, 4, 4, 7] |
| [1, 2, 2, 4, 7] daxilində 2–4 | [2, 2, 4]. Tərs və siyahıdan kənar intervallarda nəticə boşdur. |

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

Ən asan gözdən qaçan səhv eyni qiymətli məhsullarla bağlı idi. Testdə təkcə qiymətlərə baxsaydıq, hər üç üsul düzgün görünərdi. ID-ləri də yoxlayanda Quick Sort-un niyə uyğun olmadığı aydın oldu. Digər məhdudiyyət Merge Sort-da siyahının hissələrə köçürülməsidir.

10 milyondan çox məhsul üçün əvvəlcə bir köməkçi massiv ayırıb bütün birləşdirmələrdə ondan istifadə edərdim. Məlumat operativ yaddaşa sığmasa, hissələri ayrıca çeşidləyib diskə yazardım. Sonra hissələri birləşdirərkən bərabər qiymətlər üçün ilkin sıra nömrəsini də nəzərə alardım. Bu ölçüdə sınaq aparılmayıb.

## Süni intellektdən istifadə

Lab 1-dən götürülən bağlı siyahı istisna olmaqla, Python kodunu və hesabatı Codex hazırladı. Testləri və vaxt ölçmələrini də Codex icra etdi.

### AI üçün 25 nümunə sual

1. İki məhsulun qiyməti eynidirsə, onların yerinin dəyişdiyini necə yoxlaya bilərəm?
2. Qiyməti 19.99 əvəzinə 1999 qəpik kimi saxlamağın nə üstünlüyü var?
3. Məhsullar əvvəlcədən reytinqə görə düzülməyibsə, stabil çeşidləmə bunu düzəldəcək?
4. Insertion Sort-un [25, 25, 8] üzərində necə işlədiyini addım-addım göstərə bilərsən?
5. Insertion Sort-da `>` yerinə `>=` yazsam, nə dəyişər?
6. Merge Sort-da niyə `len(a) < 2` yazırıq? Təkcə `len(a) == 1` kifayət etmir?
7. İki qiymət bərabər olanda Merge Sort niyə soldakı məhsulu götürür?
8. Siyahıda 5 məhsul varsa, Merge Sort onu necə iki hissəyə bölür?
9. Quick Sort-un eyni qiymətli məhsulların sırasını pozduğu sadə bir nümunə göstərə bilərsən?
10. Dayaq elementi həmişə ortadan seçsəm, Quick Sort yenə də yavaş işləyə bilər?
11. Quick Sort-da niyə bir hissə üçün rekursiyadan, digəri üçün dövrdən istifadə olunur?
12. Sıralanmamış siyahıda ikili axtarış etsəm, hansı halda səhv cavab alaram?
13. [8, 25, 25, 49] siyahısında ilk 25-in indeksini necə tapa bilərəm?
14. 10–30 manat aralığını axtarıram, amma 10 manatlıq məhsul yoxdur. Axtarış haradan başlamalıdır?
15. `lower_bound` funksiyasında niyə `hi = len(a)` yazılır? Son indeks `len(a) - 1` deyil?
16. Bütün məhsullar seçdiyim aralığa düşsə, axtarış yenə O(log n) vaxt aparacaq?
17. Bağlı siyahını tərsinə çevirəndə növbəti düyünü ayrıca dəyişəndə saxlamasam, nə baş verər?
18. Dayanacağa əvvəl 65, sonra 70 yaşlı sərnişin gəlsə, hansı birinci minməlidir?
19. Python-da `pop(0)` niyə böyük siyahılarda gec işləyir?
20. İki kitab eyni həş xanasına düşəndə birini digərinin üzərinə yazmadan necə saxlaya bilərəm?
21. İkili axtarış ağacına ədədləri artan sıra ilə əlavə etsəm, axtarış niyə yavaşlayar?
22. İki çeşidləmə alqoritmini müqayisə edəndə hər ikisinə eyni siyahını vermək olar, yoxsa surətini çıxarmalıyam?
23. Python-da yalnız çeşidləməyə sərf olunan vaxtı millisaniyə ilə necə ölçə bilərəm?
24. Θ ilə orta halın fərqini Insertion Sort üzərində izah edə bilərsən?
25. Məhsul sayı iki dəfə artanda Insertion Sort-un vaxtı niyə təxminən dörd dəfə artır?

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

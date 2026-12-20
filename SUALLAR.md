# 25 sual və qısa cavab

[Hesabata qayıt](README.md) · [Mağaza proqramı](shop.py) · [Testlər](test_project.py)

## Məhsulların sırası

### 1. Qiymətlər düz sıralanıbsa, nəticə necə səhv ola bilər?

Siçan və qulaqlıq 25 manatdır. Hər iki sırada ekranda 25, 25 görünür. Amma reytinqi 4,9 olan siçan əvvəldə idisə, çeşidləmədən sonra da 4,6 reytinqli qulaqlıqdan qabaqda qalmalıdır.

### 2. Qiymət niyə qəpiklə saxlanır?

19,99 manat proqramda 1999 olur. Tam ədədlərlə işləyəndə qiymət sərhədlərini qəpik dəqiqliyi ilə müqayisə etmək asandır.

### 3. Stabil çeşidləmə reytinqi özü düzəldirmi?

Xeyr. Əgər eyni qiymətli məhsullar əvvəlcə 4,6 və 4,9 ardıcıllığında gəlibsə, elə də qalacaq. Reytinqi yüksək olanı əvvəl göstərmək üçün giriş əvvəlcədən həmin qaydada düzülməlidir.

### 4. Insertion Sort [25, 25, 8] siyahısında neçə sürüşdürmə edir?

İkinci 25 yerində qalır. 8-i əvvələ keçirmək üçün hər iki 25 bir mövqe sağa sürüşür. Cəmi iki sürüşdürmə olur.

### 5. Insertion Sort-da `>` işarəsini `>=` ilə əvəz etsək, nə dəyişər?

İkinci 25 birinci 25-i sağa sürüşdürər. Qiymətlər düzgün görünsə də, məhsulların əvvəlki sırası pozular.

## Rekursiya və çeşidləmə

### 6. Merge Sort-da rekursiya nə vaxt dayanır?

Hissədə bir məhsul qalanda onun yeri artıq bəllidir. `len(a) < 2` şərti boş siyahını da əhatə edir.

### 7. Merge Sort bərabər qiymətlərdə niyə sol tərəfi seçir?

Sol hissədəki məhsul ilkin siyahıda daha qabaqda olub. Müqayisədə `<=` işlətmək bu ardıcıllığı saxlayır.

### 8. [A25, B25, C8] necə birləşir?

Sağ hissə əvvəlcə [C8, B25] olur. Onu [A25] ilə birləşdirəndə 8 kiçik olduğu üçün C seçilir. Sonra 25-lər bərabərdir, soldakı A götürülür. Nəticə [C8, A25, B25] olur.

### 9. Eyni nümunədə Quick Sort hansı addımda sıranı pozur?

Dayaq qiyməti ortadakı 25-dir. Soldakı A ilə sağdakı C yer dəyişir. [C8, B25, A25] alınır. B artıq A-dan qabaqdadır.

### 10. Quick Sort-da ortadakı elementi seçmək həmişə bərabər bölgü verirmi?

Xeyr. Məsələn, [9, 8, 1, 7, 6] siyahısının ortasındakı 1 ən kiçik qiymətdir. Belə qeyri-bərabər bölgülər təkrarlansa, vaxt Θ(n²)-ə çata bilər.

### 11. Niyə Quick Sort yalnız kiçik hissə üçün özünü çağırır?

Kiçik hissə ən çoxu cari hissənin yarısı qədərdir. Böyük hissə dövrlə emal olunur. Beləcə eyni anda açıq qalan çağırışların sayı O(log n) olur.

## Qiymət intervalı

### 12. İkili axtarışdan əvvəl siyahı niyə sıralanır?

[25, 8, 49] siyahısında 25-i axtaranda ortadakı 8-ə baxıb sola getməsək, 25-i itirərik. Sıralanmış siyahıda isə hansı yarını kənara qoymağın mümkün olduğunu bilirik.

### 13. `lower_bound` iki 25-dən birincisini necə tapır?

[8, 25, 25, 49] üçün ilk orta indeks 2-dir. 25 tapılanda axtarış dayanmaz, sağ sərhəd 2-yə çəkilər. İndeks 1-də də 25 var. İndeks 0-da 8 kiçik olduğundan cavab 1 olur.

### 14. Aşağı sərhəd 10 manatdırsa, siyahıda 10 mütləq olmalıdır?

Xeyr. [8, 25, 25, 49] üçün 10-dan kiçik olmayan ilk qiymət 25-dir. 10–30 manat sorğusu hər iki 25-i qaytarır.

### 15. Niyə `hi` başlanğıcda `len(a)` olur?

Sağ sərhəd axtarış sahəsinə daxil deyil. Bütün qiymətlər sorğudan kiçikdirsə, nəticə siyahının uzunluğu olur. Proqram həmin indeksdən oxumadan dayanır.

### 16. İnterval axtarışı həmişə O(log n) çəkir?

İlk mövqeyi tapmaq O(log n) çəkir. Sonra k məhsul nəticəyə yazılır. Sorğu bütün mağazanı əhatə edəndə k = n olur.

## Laboratoriya nümunələri

### 17. Bağlı siyahını tərsinə çevirəndə növbəti düyünü niyə yadda saxlayırıq?

[10 → 20 → 30] siyahısında 10-un bağlantısını dəyişməzdən əvvəl 20-yə istinadı saxlamaq lazımdır. Əks halda qalan düyünlərə keçə bilmərik. [Koda bax](portfolio/linkedlist.py)

### 18. Dayanacağa 64, 65 və 70 yaşlı sərnişinlər bu sıra ilə gəlsə, kim birinci minər?

65 yaşlı sərnişin. 65 və 70 yaşlılar eyni üstünlüklü növbədədir. Onların arasında əvvəl gələn birinci minir. Sonuncu 64 yaşlı sərnişindir. [Koda bax](portfolio/queue_lab.py)

### 19. Növbədən ilk sərnişini çıxarmaq niyə vaxt aparır?

Python siyahısında `pop(0)` qalan elementləri bir mövqe sola sürüşdürür. Böyük növbədə ilk və son düyünə istinad saxlayan bağlı siyahı ilə bu əməliyyatı Θ(1) vaxtda etmək olar.

### 20. 101 və 104 eyni həş xanasına düşürsə, kitablar necə ayrılır?

Hər kitabın açarı və adı birlikdə saxlanır. Proqram xananın içindəki açarları müqayisə edir. 104 soruşulanda “Dəli Kür” qaytarılır. [Koda bax](portfolio/catalog.py)

### 21. BST-yə 8, 3, 10, 6 əlavə ediləndə 7-ni necə axtarırıq?

8-dən sola, 3-dən sağa, 6-dan yenə sağa keçirik. Orada düyün yoxdur. Deməli, 7 ağacda yoxdur. [Koda bax](portfolio/bst.py)

## Ölçmələr və nəticələr

### 22. 108 icra necə alınıb?

4 siyahı ölçüsü × 3 giriş sırası × 3 alqoritm × 3 təkrar. [CSV-də](results/times.csv) hər sətirdə üç təkrar olduğu üçün 36 məlumat sətri var.

### 23. Vaxt ölçməsinə niyə siyahının surətini çıxarmaq daxil edilmir?

Alqoritmlər siyahını yerində dəyişir. Hər birinə eyni başlanğıc vəziyyəti vermək üçün surət əvvəlcədən hazırlanır. Taymer yalnız çeşidləmə çağırışını əhatə edir. [Ölçmə kodu](benchmark.py)

### 24. Θ orta hal deməkdir?

Xeyr. Θ verilmiş hal üçün sıx sərhəddir. Məsələn, Insertion Sort-un ən yaxşı halı Θ(n), ən pis halı Θ(n²)-dir. Hər iki halda Θ işlətmək düzgündür.

### 25. Təsadüfi girişdə 5 000-dən 10 000 məhsula keçəndə nə dəyişdi?

Insertion Sort təxminən 377 ms-dən 1 524 ms-ə, Merge Sort 6,60 ms-dən 14,22 ms-ə yüksəldi. Birincidə vaxt təxminən dördqat, ikincidə iki dəfədən bir qədər çox artdı. Bu müşahidə nəzəri artımla uyğun gəlir, amma iki ölçmə təkbaşına mürəkkəbliyi sübut etmir.

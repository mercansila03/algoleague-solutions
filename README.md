# algoleague Solutions | algoleague Çözümleri

Python solutions for algorithmic problems on [algoleague](https://algoleague.com/).  
[algoleague](https://algoleague.com/) platformundaki algoritma problemleri için yazdığım Python çözümleri.

---

## 1. Ice Cream Yum Yum (`ice_cream.py`)

### Problem Statement | Problem Tanımı
**EN:** Omar and Havva go to an ice cream shop that has **N** different types of ice cream, each with **A_i** kilograms available. Omar wants to eat as much ice cream as possible. He decides to eat **N - 1** types completely and leave only **1** type for Havva. What is the maximum total amount of ice cream Omar can eat?

**TR:** Ömer ve Havva, içinde **N** farklı çeşit dondurma bulunan bir dondurmacıya gider. Her dondurma çeşidinden dükkanda **A_i** kilogram vardır. Ömer olabildiğince çok dondurma yemek istediği için **N - 1** çeşidin tamamını yemeye ve Havva'ya sadece **1** çeşit bırakmaya karar verir. Ömer'in yiyebileceği en fazla dondurma miktarı kaç kilogramdır?

### Input & Output Format | Girdi ve Çıktı Formatı
* **Input (Girdi):**
  * **1st Line / 1. Satır:** Number of ice cream types (**N**) / Dondurma çeşidi sayısı (**N**)
  * **2nd Line / 2. Satır:** Kilograms of each ice cream type separated by spaces / Her bir dondurma çeşidinin aralarında boşluk bırakılmış kilogram miktarları
* **Output (Çıktı):**
  * Maximum kilograms of ice cream Omar can eat / Ömer'in yiyebileceği maksimum dondurma miktarı (tek bir tam sayı)

### Constraints | Kısıtlamalar
* `2 <= N <= 100.000` (Çeşit sayısı)
* `1 <= A_i <= 1.000` (Her bir çeşidin kilogramı)

### Step-by-Step Solution Logic | Adım Adım Çözüm Mantığı
1. **EN:** Read the total number of ice cream types (`N`) from the first line.  
   **TR:** İlk satırdan toplam dondurma çeşidi sayısını (`N`) okuruz.
2. **EN:** Read the second line, split the numbers by spaces, convert them to integers, and store them in a list called `dondurmalar`.  
   **TR:** İkinci satırdaki sayıları boşluklardan bölüp tam sayıya çevirir ve `dondurmalar` adlı bir listeye kaydederiz.
3. **EN:** To maximize his portion, Omar must leave the lightest (minimum) ice cream type to Havva and eat all the remaining ones. Instead of adding them one by one, we calculate the sum of all ice creams (`sum(dondurmalar)`) and subtract the smallest amount (`min(dondurmalar)`).  
   **TR:** Ömer'in en çok dondurmayı yiyebilmesi için Havva'ya kilogramı en az olan çeşidi bırakıp geri kalan tüm çeşitleri kendisi yemesi gerekir. Tek tek toplamak yerine tüm dondurmaların toplamını (`sum(dondurmalar)`) bulup içlerindeki en küçük miktarı (`min(dondurmalar)`) çıkarırız.

### Examples | Örnekler

**Example 1 / Örnek 1**
* **Input / Girdi:**
  ```text
  8
  10 3 8 9 7 5 5 5

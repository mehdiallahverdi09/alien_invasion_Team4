# Sualtı Qayıq Müdafiəsi (Alien Invasion — fərdi tema)

Pygame ilə yazılmış oyun: qayıq **solda** durur, **sağdan** rəngli balıqlar gəlir.
Torpeda ilə balığı vuranda **rəngin adı ekrana yazılır** və **vurulan balıqlar sayılır**.
Python Crash Course (Fəsil 9 və 12) əsasında komanda layihəsi.

## Quraşdırma və işə salma

```bash
python -m venv venv
# Windows:   venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python alien_invasion.py
```

## İdarəetmə

| Düymə | Nə edir |
|-------|---------|
| Siçan və ya ↑ / ↓ + Enter | Menyuda seçim |
| ↑ / ↓ (və ya W / S) | Qayığı yuxarı / aşağı hərəkət etdirir |
| Space | Torpeda atır (eyni anda ən çox 5) |
| Shift (basılı) | Turbo — sürət 2 dəfə artır |
| P, Esc və ya sağ yuxarıdakı **Pauza** düyməsi | Pauza (pəncərədən çıxanda avtomatik də olur) |
| Q və ya pəncərənin X düyməsi | Oyundan çıxır |

## Oyun qaydası

- Balıqlar 6 rəngdə olur: Qırmızı, Narıncı, Sarı, Yaşıl, Bənövşəyi, Çəhrayı.
- Balıq vurulanda yuxarıda həmin rəngdə yazı çıxır (məs. "Çəhrayı balıq vuruldu!").
- **Oyun bitmə qaydası:** istənilən balıq ekranın sol kənarına çatsa, oyun bitir.
- **Rekord** `highscore.json` faylında saxlanır və oyunu bağlayıb açanda qalır (fayl `.gitignore`-dadır, hər kəsin öz rekordu olur).
- Oyun menyu ilə başlayır; `Oyna` seçəndə yeni oyun açılır.
- Yuxarı solda ümumi vurulan sayı, altda isə hər rəngin ayrıca sayı göstərilir.

## Layihə strukturu və komanda bölgüsü

| Üzv | Rol | Fayllar |
|-----|-----|---------|
| (ad soyad) | Sistem Memarı və Layihə Lideri | `settings.py`, `alien_invasion.py`, `game_stats.py`, `highscore.py`, `requirements.txt` |
| (ad soyad) | Oyunçu və Dizayn Mühəndisi | `ship.py`, `background.py`, `menu_decor.py`, `fonts.py`, `images/`, `fonts/` |
| (ad soyad) | Silah, Mərmi və Balıq Mühəndisi | `bullet.py`, `fish.py` |
| (ad soyad) | İdarəetmə və Ekran Mühəndisi | `game_functions.py`, `scoreboard.py`, `menu.py`, `button.py`, `README.md` |

- `alien_invasion.py` — əsas dövrə
- `settings.py` — bütün ayarlar (`Settings`): ekran, sürətlər, balıq rəngləri
- `game_stats.py` — vurulan say, rəng sayları, son vurulan rəng (`GameStats`)
- `ship.py` — solda duran, yuxarı-aşağı gedən qayıq (`Ship`)
- `bullet.py` — sağa uçan torpeda (`Bullet`)
- `fish.py` — sağdan gələn rəngli balıq (`Fish`)
- `scoreboard.py` — yuxarıdakı xal paneli (`Scoreboard`)
- `background.py` — dəniz mənzərəsi və qabarcıqlar (`Background`)
- `menu.py`, `button.py` — əsas menyu, pauza menyusu və təlimat ekranı
- `menu_decor.py` — əsas menyunun arxasında üzən balıqlar və qayıq
- `highscore.py` — rekordu fayla yazır / oxuyur
- `fonts.py`, `fonts/` — DejaVu şrifti (Azərbaycan hərfləri hər kompüterdə düzgün çıxsın deyə)
- `game_functions.py` — hadisələr, toqquşma, balıq yaratma, ekran çəkmə
- `sideways_shooter.py` — ilk bonus versiya (dəyişdirilməyib)
- `images/`, `sounds/` — şəkil və səs faylları

## Axıcılıq (FPS)

Hərəkət kadr sayına yox, **vaxta** (piksel/saniyə) görə hesablanır, ekran isə vsync ilə açılır. Beləcə oyun 60, 144 və ya zəif kompüterdə eyni sürətlə və yırtılmadan gedir. Sürətləri `settings.py`-da dəyişə bilərsiniz.

"""Builds the public pages in ten languages: home, Mini Games, Pounce, Pixnora,
plus sitemap.xml and robots.txt. Texts: tools/content.json (approved App Store
texts and in-app game names) and the strings below.  Run: python3 tools/build.py
"""
import json, os
from html import escape as e
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.tinygamerai.com'
C = json.load(open(f'{ROOT}/tools/content.json'))
LANGS = {'en': ('en', 'English'), 'tr': ('tr', 'Türkçe'), 'de': ('de', 'Deutsch'), 'fr': ('fr', 'Français'),
         'es': ('es', 'Español'), 'pt': ('pt-BR', 'Português'), 'ja': ('ja', '日本語'), 'ko': ('ko', '한국어'),
         'zh': ('zh-Hans', '简体中文'), 'ar': ('ar', 'العربية')}
MAIL = '<a href="mailto:support@tinygamerai.com">support@tinygamerai.com</a>'
REFUND = '<a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>'

# apps, support, App Store button, privacy, terms, "see {app}", home title, home h1, home intro, support line
U = {
 'en': ('Apps', 'Support', 'Get it on the App Store', 'Privacy Policy', 'Terms of Use', 'See {}', 'TinyGamer: iPhone apps', 'Small apps for iPhone.', 'Games for you, games for your cat, and a faster way to clear out your photos. Pick one to see what it does.', 'Write to {} and tell us which app and which iPhone you use.'),
 'tr': ('Uygulamalar', 'Destek', 'App Store’dan indir', 'Gizlilik Politikası', 'Kullanım Koşulları', '{} sayfasına git', 'TinyGamer: iPhone uygulamaları', 'iPhone için küçük uygulamalar.', 'Senin için oyunlar, kedin için oyunlar ve fotoğraflarını temizlemenin hızlı yolu. Ne yaptığını görmek için birini seç.', '{} adresine yaz; hangi uygulamayı ve hangi iPhone’u kullandığını belirt.'),
 'de': ('Apps', 'Hilfe', 'Im App Store laden', 'Datenschutz', 'Nutzungsbedingungen', '{} ansehen', 'TinyGamer: Apps fürs iPhone', 'Kleine Apps fürs iPhone.', 'Spiele für dich, Spiele für deine Katze und ein schneller Weg, deine Fotos aufzuräumen. Such dir eine App aus.', 'Schreib an {} und nenne uns die App und dein iPhone-Modell.'),
 'fr': ('Apps', 'Assistance', 'Télécharger dans l’App Store', 'Confidentialité', 'Conditions d’utilisation', 'Voir {}', 'TinyGamer : apps pour iPhone', 'De petites apps pour iPhone.', 'Des jeux pour vous, des jeux pour votre chat et une façon rapide de trier vos photos. Choisissez une app pour la découvrir.', 'Écrivez à {} en indiquant l’app et le modèle d’iPhone que vous utilisez.'),
 'es': ('Apps', 'Ayuda', 'Descargar en el App Store', 'Privacidad', 'Condiciones de uso', 'Ver {}', 'TinyGamer: apps y juegos para iPhone', 'Apps pequeñas para iPhone.', 'Juegos para ti, juegos para tu gato y una forma rápida de limpiar tus fotos. Elige una para ver qué hace.', 'Escribe a {} y dinos qué app y qué iPhone usas.'),
 'pt': ('Apps', 'Suporte', 'Baixar na App Store', 'Privacidade', 'Termos de uso', 'Ver {}', 'TinyGamer: apps para iPhone', 'Pequenos apps para iPhone.', 'Jogos para você, jogos para o seu gato e um jeito rápido de limpar suas fotos. Escolha um para ver o que ele faz.', 'Escreva para {} e diga qual app e qual iPhone você usa.'),
 'ja': ('アプリ', 'サポート', 'App Storeで入手', 'プライバシーポリシー', '利用規約', '{}を見る', 'TinyGamer：iPhoneアプリ', 'iPhoneのための小さなアプリ。', 'あなたのためのゲーム、ネコのためのゲーム、そして写真をすばやく整理するアプリ。気になるものを選んでください。', '{} まで、お使いのアプリとiPhoneの機種を添えてご連絡ください。'),
 'ko': ('앱', '지원', 'App Store에서 받기', '개인정보 처리방침', '이용 약관', '{} 보기', 'TinyGamer: iPhone 앱', 'iPhone을 위한 작은 앱.', '나를 위한 게임, 고양이를 위한 게임, 그리고 사진을 빠르게 정리하는 앱. 하나를 골라 살펴보세요.', '{}(으)로 사용 중인 앱과 iPhone 기종을 알려 주세요.'),
 'zh': ('应用', '支持', '前往 App Store 下载', '隐私政策', '使用条款', '查看{}', 'TinyGamer：iPhone 应用', '为 iPhone 打造的小应用。', '给你玩的游戏、给猫咪玩的游戏，还有快速清理照片的工具。选一个看看吧。', '请发邮件至 {}，并告诉我们你使用的应用和 iPhone 型号。'),
 'ar': ('التطبيقات', 'الدعم', 'نزّله من App Store', 'سياسة الخصوصية', 'شروط الاستخدام', 'اعرض {}', 'TinyGamer: تطبيقات iPhone', 'تطبيقات صغيرة لهاتف iPhone.', 'ألعاب لك وألعاب لقطتك وطريقة أسرع لتنظيف صورك. اختر تطبيقًا لتتعرّف عليه.', 'راسلنا على {} واذكر التطبيق وطراز iPhone الذي تستخدمه.'),
}
# name, title, h1, "a few of the games", "all 43 games", puzzle, board, word, arcade
MINI = {
 'en': ('Mini Games', 'Mini Games: 43 Free Offline Games for iPhone', '43 games. No internet needed.', 'A few of the games', 'All 43 games', 'Cards and puzzles', 'Board games', 'Word games', 'Arcade'),
 'tr': ('Mini Oyunlar', 'Mini Oyunlar: iPhone için 43 ücretsiz internetsiz oyun', '43 oyun. İnternet gerekmez.', 'Oyunlardan birkaçı', '43 oyunun tamamı', 'Kart ve bulmaca', 'Masa oyunları', 'Kelime oyunları', 'Arcade'),
 'de': ('Minispiele', 'Minispiele: 43 kostenlose Offline-Spiele fürs iPhone', '43 Spiele. Ganz ohne Internet.', 'Einige der Spiele', 'Alle 43 Spiele', 'Karten und Rätsel', 'Brettspiele', 'Wortspiele', 'Arcade'),
 'fr': ('Mini Jeux', 'Mini Jeux : 43 jeux gratuits sans internet sur iPhone', '43 jeux. Sans internet.', 'Quelques-uns des jeux', 'Les 43 jeux', 'Cartes et réflexion', 'Jeux de plateau', 'Jeux de mots', 'Arcade'),
 'es': ('Minijuegos', 'Minijuegos: 43 juegos gratis sin internet para iPhone', '43 juegos. Sin internet.', 'Algunos de los juegos', 'Los 43 juegos', 'Cartas y puzzles', 'Juegos de mesa', 'Juegos de palabras', 'Arcade'),
 'pt': ('Minijogos', 'Minijogos: 43 jogos grátis sem internet para iPhone', '43 jogos. Sem internet.', 'Alguns dos jogos', 'Todos os 43 jogos', 'Cartas e puzzles', 'Jogos de tabuleiro', 'Jogos de palavras', 'Arcade'),
 'ja': ('ミニゲーム', 'ミニゲーム：オフラインで遊べる無料ゲーム43種（iPhone）', '43のゲーム。ネット不要。', '収録ゲームの一部', '全43ゲーム', 'カードとパズル', 'ボードゲーム', 'ワードゲーム（英単語）', 'アーケード'),
 'ko': ('미니게임', '미니게임: 인터넷 없이 즐기는 무료 게임 43개 (iPhone)', '게임 43개. 인터넷 없이.', '게임 미리 보기', '게임 43개 전체', '카드와 퍼즐', '보드 게임', '단어 게임(영어)', '아케이드'),
 'zh': ('小游戏合集', '小游戏合集：43 款免费离线游戏（iPhone）', '43 款游戏，无需联网。', '部分游戏', '全部 43 款游戏', '纸牌与益智', '棋类游戏', '文字游戏（英文）', '街机'),
 'ar': ('ألعاب صغيرة', 'ألعاب صغيرة: 43 لعبة مجانية بدون إنترنت على iPhone', '43 لعبة. بدون إنترنت.', 'بعض الألعاب', 'كل الألعاب الـ43', 'ورق وألغاز', 'ألعاب لوحية', 'ألعاب كلمات (بالإنجليزية)', 'أركيد'),
}
# Mini Games support: ads after buying, new phone, refund, something else
HELP = {
 'en': (('I bought Premium but still see ads', 'Open Settings in the app and tap "Restore purchases". Use the same Apple Account you bought it with.'), ('I changed phones and my progress is gone', 'Progress is stored only on the phone, so it does not move to a new one. Premium can be restored.'), ('I want a refund', 'Apple handles all refunds. Ask for one at {}.'), ('Something else', 'Write to {} and tell us which game and which iPhone you use.')),
 'tr': (('Premium aldım ama hâlâ reklam görüyorum', 'Uygulamada Ayarlar’ı aç ve satın alımları geri yükle seçeneğine dokun. Satın alırken kullandığın Apple Hesabı ile giriş yapmış ol.'), ('Telefon değiştirdim, ilerlemem gitti', 'İlerleme yalnızca telefonda saklanır, bu yüzden yeni telefona taşınmaz. Premium geri yüklenebilir.'), ('Para iadesi istiyorum', 'İadeleri Apple yönetir. {} adresinden isteyebilirsin.'), ('Başka bir konu', '{} adresine yaz; hangi oyunu ve hangi iPhone’u kullandığını belirt.')),
 'de': (('Ich habe Premium gekauft und sehe trotzdem Werbung', 'Öffne in der App die Einstellungen und stelle deine Käufe wieder her. Nutze denselben Apple Account wie beim Kauf.'), ('Neues iPhone, und mein Fortschritt ist weg', 'Der Fortschritt liegt nur auf dem Gerät und zieht nicht mit um. Premium lässt sich wiederherstellen.'), ('Ich möchte eine Erstattung', 'Erstattungen bearbeitet Apple. Beantrage sie unter {}.'), ('Etwas anderes', 'Schreib an {} und nenne uns das Spiel und dein iPhone-Modell.')),
 'fr': (('J’ai acheté Premium mais je vois encore des publicités', 'Ouvrez les réglages de l’app et restaurez vos achats. Utilisez le compte Apple avec lequel vous avez acheté.'), ('J’ai changé de téléphone et perdu ma progression', 'La progression est enregistrée uniquement sur le téléphone, elle ne suit donc pas sur un nouveau. Premium peut être restauré.'), ('Je veux un remboursement', 'Apple gère tous les remboursements. Faites la demande sur {}.'), ('Autre chose', 'Écrivez à {} en indiquant le jeu et le modèle d’iPhone que vous utilisez.')),
 'es': (('Compré Premium y sigo viendo anuncios', 'Abre los ajustes de la app y restaura tus compras. Usa la misma cuenta de Apple con la que compraste.'), ('Cambié de teléfono y perdí mi progreso', 'El progreso se guarda solo en el teléfono, así que no pasa a uno nuevo. Premium sí se puede restaurar.'), ('Quiero un reembolso', 'Apple gestiona todos los reembolsos. Pídelo en {}.'), ('Otra cosa', 'Escribe a {} y dinos qué juego y qué iPhone usas.')),
 'pt': (('Comprei o Premium e ainda vejo anúncios', 'Abra os ajustes do app e restaure suas compras. Use a mesma Conta Apple da compra.'), ('Troquei de celular e perdi meu progresso', 'O progresso fica salvo só no celular, por isso não passa para um novo. O Premium pode ser restaurado.'), ('Quero um reembolso', 'A Apple cuida de todos os reembolsos. Peça em {}.'), ('Outro assunto', 'Escreva para {} e diga qual jogo e qual iPhone você usa.')),
 'ja': (('Premiumを購入したのに広告が出ます', 'アプリの設定を開き、購入を復元してください。購入時と同じApple Accountをお使いください。'), ('機種変更したら進行状況が消えました', '進行状況はiPhoneの中だけに保存されるため、新しい機種には移りません。Premiumは復元できます。'), ('返金してほしい', '返金はすべてAppleが対応します。{} から申請してください。'), ('その他', '{} まで、ゲーム名とiPhoneの機種を添えてご連絡ください。')),
 'ko': (('Premium을 구매했는데 광고가 나와요', '앱의 설정을 열고 구매 항목을 복원하세요. 구매할 때 쓴 Apple 계정을 사용해야 합니다.'), ('휴대폰을 바꿨더니 진행 상황이 사라졌어요', '진행 상황은 휴대폰에만 저장되므로 새 기기로 옮겨지지 않습니다. Premium은 복원할 수 있습니다.'), ('환불받고 싶어요', '환불은 모두 Apple에서 처리합니다. {}에서 요청하세요.'), ('다른 문의', '{}(으)로 게임 이름과 iPhone 기종을 알려 주세요.')),
 'zh': (('我买了 Premium，但仍然看到广告', '打开应用内的设置，恢复购买。请使用购买时的同一个 Apple 账户。'), ('换了手机，进度没了', '进度只保存在手机上，不会转移到新手机。Premium 可以恢复。'), ('我想退款', '所有退款均由 Apple 处理，请在 {} 申请。'), ('其他问题', '请发邮件至 {}，并告诉我们游戏名称和 iPhone 型号。')),
 'ar': (('اشتريت Premium وما زلت أرى الإعلانات', 'افتح الإعدادات في التطبيق واستعد مشترياتك. استخدم حساب Apple نفسه الذي اشتريت به.'), ('غيّرت هاتفي واختفى تقدمي', 'يُحفظ التقدم على الهاتف فقط، لذلك لا ينتقل إلى هاتف جديد. يمكن استعادة Premium.'), ('أريد استرداد المبلغ', 'تتولى Apple جميع طلبات الاسترداد. قدّم طلبك عبر {}.'), ('أمر آخر', 'راسلنا على {} واذكر اللعبة وطراز iPhone الذي تستخدمه.')),
}
# title, h1, "20 games", "how it works", "play safely", cat sounds
POUNCE = {
 'en': ('Pounce Cat Game: Games for Cats on iPhone and iPad', 'A hunting ground for your cat.', '20 games for cats', 'Made for paws', 'Play together', 'Cat sounds'),
 'tr': ('Pounce: iPhone ve iPad’de kediler için oyunlar', 'Kedin için bir av alanı.', 'Kediler için 20 oyun', 'Patiler için yapıldı', 'Birlikte oynayın', 'Kedi sesleri'),
 'de': ('Pounce: Spiele für Katzen auf iPhone und iPad', 'Ein Jagdrevier für deine Katze.', '20 Spiele für Katzen', 'Für Pfoten gemacht', 'Spielt zusammen', 'Katzenlaute'),
 'fr': ('Pounce : jeux pour chats sur iPhone et iPad', 'Un terrain de chasse pour votre chat.', '20 jeux pour chats', 'Conçu pour les pattes', 'Jouez ensemble', 'Sons de chat'),
 'es': ('Pounce: juegos para gatos en iPhone y iPad', 'Un coto de caza para tu gato.', '20 juegos para gatos', 'Hecho para patas', 'Jugad juntos', 'Sonidos de gato'),
 'pt': ('Pounce: jogos para gatos no iPhone e iPad', 'Um campo de caça para o seu gato.', '20 jogos para gatos', 'Feito para patas', 'Brinquem juntos', 'Sons de gato'),
 'ja': ('Pounce：猫用ゲームアプリ（iPhone・iPad）', 'スマホがネコの狩り場に。', 'ネコのための20のゲーム', '肉球にやさしい設計', '一緒に遊ぼう', 'ネコの声'),
 'ko': ('Pounce: 고양이를 위한 게임 (iPhone·iPad)', '고양이를 위한 사냥터.', '고양이를 위한 게임 20가지', '고양이 발에 맞춘 기능', '함께 놀아 주세요', '고양이 소리'),
 'zh': ('Pounce：iPhone 和 iPad 上的逗猫游戏', '给猫咪的狩猎场。', '20 款逗猫游戏', '为猫爪设计', '陪它一起玩', '猫咪声音'),
 'ar': ('Pounce: ألعاب للقطط على iPhone وiPad', 'ساحة صيد لقطتك.', '20 لعبة للقطط', 'مصمَّم للمخالب', 'العبا معًا', 'أصوات القطط'),
}
# title, h1, "what it looks like"
PIX = {
 'en': ('Pixnora: Swipe Photo Cleaner for iPhone Storage', 'Clear out your photos, one swipe at a time.', 'A look inside'),
 'tr': ('Pixnora: iPhone için kaydırmalı fotoğraf temizleyici', 'Fotoğraflarını kaydırarak temizle.', 'Uygulamanın içi'),
 'de': ('Pixnora: iPhone-Fotos aufräumen und Speicher freigeben', 'Fotos aufräumen, Wisch für Wisch.', 'Ein Blick in die App'),
 'fr': ('Pixnora : nettoyer ses photos et libérer l’iPhone', 'Triez vos photos, un geste à la fois.', 'Un aperçu de l’app'),
 'es': ('Pixnora: limpiar fotos y liberar espacio en iPhone', 'Limpia tus fotos, un gesto cada vez.', 'La app por dentro'),
 'pt': ('Pixnora: limpar fotos e liberar espaço no iPhone', 'Limpe suas fotos, um gesto de cada vez.', 'O app por dentro'),
 'ja': ('Pixnora：スワイプで写真整理、iPhoneの容量を確保', 'スワイプで、写真をすっきり整理。', 'アプリの画面'),
 'ko': ('Pixnora: 스와이프 사진 정리로 iPhone 공간 확보', '스와이프로 끝내는 사진 정리.', '앱 화면'),
 'zh': ('Pixnora：滑动清理照片，释放 iPhone 空间', '滑一滑，照片就清理好了。', '应用界面'),
}
PIX_AR = 'اسحب لليسار للحذف ولليمين للاحتفاظ. اعثر على الصور المتشابهة وأكبر مقاطع الفيديو. تبقى صورك على iPhone. (الصفحة بالإنجليزية)'

# shown to visitors whose browser uses another language than the page
HINT = {'en': 'This page is also in English', 'tr': 'Bu sayfanın Türkçesi de var', 'de': 'Diese Seite gibt es auch auf Deutsch', 'fr': 'Cette page existe aussi en français',
        'es': 'Esta página también está en español', 'pt': 'Esta página também está em português', 'ja': 'このページは日本語でも読めます', 'ko': '이 페이지는 한국어로도 볼 수 있어요',
        'zh': '本页面也有简体中文版', 'ar': 'هذه الصفحة متوفرة بالعربية أيضًا'}
# Pixnora support: deleted by mistake, uploads, restore Pro, cancel, only some photos, refund, something else
PIX_HELP = {
 'en': (('I deleted something by mistake', 'Open the Photos app and look in Recently Deleted. Items stay there for 30 days and can be recovered.'), ('Are my photos uploaded anywhere?', 'No. Everything happens on your iPhone.'), ('How do I get Pro back on a new phone?', 'Open Settings in the app and restore your purchases, signed in with the Apple Account you bought with.'), ('How do I cancel my subscription?', 'In iOS Settings, tap your name, then Subscriptions, then Pixnora. Pro stays active until the end of the paid period.'), ('The app shows only some of my photos', 'You may have given limited access. In iOS Settings, open Privacy & Security, then Photos, then Pixnora, and allow full access.')),
 'tr': (('Yanlışlıkla bir şey sildim', 'Fotoğraflar uygulamasında Son Silinenler’e bak. Silinenler orada 30 gün kalır ve geri alınabilir.'), ('Fotoğraflarım bir yere yükleniyor mu?', 'Hayır. Her şey iPhone’unda yapılır.'), ('Yeni telefonda Pro’yu nasıl geri alırım?', 'Uygulamada Ayarlar’ı aç ve satın alımları geri yükle. Satın aldığın Apple Hesabı ile giriş yapmış ol.'), ('Aboneliği nasıl iptal ederim?', 'iOS Ayarlar’da adına, Abonelikler’e, sonra Pixnora’ya dokun. Pro, ödenen dönemin sonuna kadar açık kalır.'), ('Uygulama fotoğraflarımın yalnızca bir kısmını gösteriyor', 'Sınırlı erişim vermiş olabilirsin. iOS Ayarlar’da Gizlilik ve Güvenlik, Fotoğraflar, Pixnora yolunu izle ve tam erişim ver.')),
 'de': (('Ich habe versehentlich etwas gelöscht', 'Schau in der Fotos-App unter „Zuletzt gelöscht“ nach. Dort bleiben Objekte 30 Tage und lassen sich wiederherstellen.'), ('Werden meine Fotos hochgeladen?', 'Nein. Alles passiert auf deinem iPhone.'), ('Wie bekomme ich Pro auf einem neuen iPhone zurück?', 'Öffne in der App die Einstellungen und stelle deine Käufe wieder her, angemeldet mit dem Apple Account vom Kauf.'), ('Wie kündige ich mein Abo?', 'Tippe in den iOS-Einstellungen auf deinen Namen, dann auf Abonnements und Pixnora. Pro bleibt bis zum Ende des bezahlten Zeitraums aktiv.'), ('Die App zeigt nur einen Teil meiner Fotos', 'Vielleicht hast du nur eingeschränkten Zugriff erlaubt. Öffne in den iOS-Einstellungen Datenschutz & Sicherheit, Fotos, Pixnora und erlaube vollen Zugriff.')),
 'fr': (('J’ai supprimé quelque chose par erreur', 'Dans l’app Photos, ouvrez Supprimés récemment. Les éléments y restent 30 jours et peuvent être récupérés.'), ('Mes photos sont-elles envoyées quelque part ?', 'Non. Tout se passe sur votre iPhone.'), ('Comment retrouver Pro sur un nouveau téléphone ?', 'Ouvrez les réglages de l’app et restaurez vos achats, avec le compte Apple utilisé pour l’achat.'), ('Comment résilier mon abonnement ?', 'Dans les réglages iOS, touchez votre nom, puis Abonnements, puis Pixnora. Pro reste actif jusqu’à la fin de la période payée.'), ('L’app n’affiche qu’une partie de mes photos', 'Vous avez peut-être donné un accès limité. Dans les réglages iOS, ouvrez Confidentialité et sécurité, Photos, Pixnora, puis autorisez l’accès complet.')),
 'es': (('Borré algo por error', 'En la app Fotos, abre Eliminado. Los elementos siguen ahí 30 días y se pueden recuperar.'), ('¿Se suben mis fotos a algún sitio?', 'No. Todo ocurre en tu iPhone.'), ('¿Cómo recupero Pro en un teléfono nuevo?', 'Abre los ajustes de la app y restaura tus compras con la cuenta de Apple con la que compraste.'), ('¿Cómo cancelo mi suscripción?', 'En los Ajustes de iOS, toca tu nombre, luego Suscripciones y Pixnora. Pro sigue activo hasta el final del periodo pagado.'), ('La app solo muestra algunas de mis fotos', 'Puede que hayas dado acceso limitado. En los Ajustes de iOS, abre Privacidad y seguridad, Fotos, Pixnora y permite el acceso total.')),
 'pt': (('Apaguei algo por engano', 'No app Fotos, abra Apagados. Os itens ficam lá por 30 dias e podem ser recuperados.'), ('Minhas fotos são enviadas para algum lugar?', 'Não. Tudo acontece no seu iPhone.'), ('Como recupero o Pro em um celular novo?', 'Abra os ajustes do app e restaure suas compras com a Conta Apple usada na compra.'), ('Como cancelo minha assinatura?', 'Nos Ajustes do iOS, toque no seu nome, depois em Assinaturas e Pixnora. O Pro continua ativo até o fim do período pago.'), ('O app mostra só parte das minhas fotos', 'Talvez você tenha dado acesso limitado. Nos Ajustes do iOS, abra Privacidade e Segurança, Fotos, Pixnora e permita o acesso total.')),
 'ja': (('間違えて削除してしまいました', '写真アプリの「最近削除した項目」を開いてください。30日間残り、元に戻せます。'), ('写真はどこかにアップロードされますか？', 'いいえ。すべてiPhoneの中で処理されます。'), ('新しいiPhoneでProを使うには？', 'アプリの設定を開き、購入時と同じApple Accountで購入を復元してください。'), ('サブスクリプションを解約するには？', 'iOSの設定で自分の名前、サブスクリプション、Pixnoraの順にタップします。Proは支払い済みの期間が終わるまで使えます。'), ('一部の写真しか表示されません', 'アクセスが制限されている可能性があります。iOSの設定でプライバシーとセキュリティ、写真、Pixnoraを開き、フルアクセスを許可してください。')),
 'ko': (('실수로 삭제했어요', '사진 앱의 최근 삭제된 항목을 확인하세요. 30일 동안 남아 있으며 복구할 수 있습니다.'), ('사진이 어딘가에 업로드되나요?', '아니요. 모든 작업은 iPhone 안에서 이루어집니다.'), ('새 휴대폰에서 Pro를 다시 쓰려면?', '앱의 설정을 열고 구매할 때 쓴 Apple 계정으로 구매 항목을 복원하세요.'), ('구독은 어떻게 취소하나요?', 'iOS 설정에서 내 이름, 구독, Pixnora를 차례로 탭하세요. Pro는 결제한 기간이 끝날 때까지 유지됩니다.'), ('사진이 일부만 보여요', '제한된 접근만 허용했을 수 있습니다. iOS 설정에서 개인정보 보호 및 보안, 사진, Pixnora를 열고 전체 접근을 허용하세요.')),
 'zh': (('我误删了照片', '打开“照片”应用中的“最近删除”。项目会保留 30 天，可以恢复。'), ('我的照片会被上传吗？', '不会。一切都在你的 iPhone 上进行。'), ('换新手机后如何恢复 Pro？', '打开应用内的设置，使用购买时的 Apple 账户恢复购买。'), ('如何取消订阅？', '在 iOS 设置中轻点你的姓名，再依次轻点“订阅”和 Pixnora。Pro 会保留到已付费周期结束。'), ('应用只显示了部分照片', '你可能只授予了有限访问权限。在 iOS 设置中依次打开“隐私与安全性”、“照片”、Pixnora，并允许完全访问。')),
}

APP = {'mini': ('6761134801', 'icon.png', 'GameApplication'), 'pounce': ('6824068813', 'icon-pounce.png', 'GameApplication'),
       'pixnora': ('6837404762', 'icon-pixnora.png', 'UtilitiesApplication')}
BASE = {'home': '/', 'mini': '/games/tinygamer/', 'pounce': '/games/pounce/', 'pixnora': '/pixnora/'}


GLOBE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19"/></svg>'


def hint(p, l):
    """Offers the visitor's own language, but not after they moved here from another page of the site."""
    d = json.dumps({x: [url(p, x), HINT[x]] for x in langs(p)}, ensure_ascii=False)
    return f'''<script>
(function () {{
  var pages = {d}, own = "{l}";
  if (document.referrer.indexOf(location.origin + "/") === 0) return;
  var want = (navigator.languages || [navigator.language]).map(function (x) {{ return x.slice(0, 2).toLowerCase(); }}).find(function (x) {{ return pages[x]; }});
  if (!want || want === own) return;
  var a = document.createElement("a");
  a.className = "hint"; a.href = pages[want][0]; a.lang = want; a.dir = want === "ar" ? "rtl" : "ltr"; a.textContent = pages[want][1];
  document.body.prepend(a);
}})();
</script>'''


def url(p, l):
    return BASE[p] + ('' if l == 'en' else l + '/')


def langs(p):
    return [l for l in LANGS if not (p == 'pixnora' and l == 'ar')]


def shot(src, alt, cls='phone', size=(480, 1043), lazy=True):
    return f'<img class="{cls}" src="/assets/shots/{src}" width="{size[0]}" height="{size[1]}" alt="{e(alt)}"' + (' loading="lazy"' if lazy else '') + '>'


def page(p, l, name, title, desc, main, foot=''):
    code, _ = LANGS[l]
    app = APP.get(p)
    alts = ''.join(f'<link rel="alternate" hreflang="{LANGS[x][0]}" href="{SITE}{url(p, x)}">\n' for x in langs(p))
    ld = ''
    if app:
        ld = '<script type="application/ld+json">' + json.dumps({
            '@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': name, 'description': desc,
            'operatingSystem': 'iOS', 'applicationCategory': app[2], 'inLanguage': code, 'url': SITE + url(p, l),
            'image': f'{SITE}/assets/{app[1]}', 'installUrl': f'https://apps.apple.com/app/id{app[0]}',
            'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'
        ld += f'<meta name="apple-itunes-app" content="app-id={app[0]}">\n'
    menu = ''.join(f'<li><a href="{url(p, x)}" lang="{LANGS[x][0]}" hreflang="{LANGS[x][0]}"' + (' aria-current="page"' if x == l else '') + f'>{LANGS[x][1]}</a></li>' for x in langs(p))
    links = ''.join(f'<a href="{url(p, x)}" lang="{LANGS[x][0]}" hreflang="{LANGS[x][0]}"' + (' aria-current="page"' if x == l else '') + f'>{LANGS[x][1]}</a>' for x in langs(p))
    icon = f'<img src="/assets/{app[1]}" width="44" height="44" alt="">' if app else ''
    first = f'<a href="#apps">{U[l][0]}</a>' if p == 'home' else f'<a href="{url("home", l)}">{U[l][0]}</a>'
    html = f'''<!DOCTYPE html>
<!-- Made by tools/build.py: change the texts there, not here. -->
<html lang="{code}"{' dir="rtl"' if l == 'ar' else ''}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{url(p, l)}">
{alts}<link rel="alternate" hreflang="x-default" href="{SITE}{url(p, 'en')}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{url(p, l)}">
<meta property="og:image" content="{SITE}/assets/og/{p}.jpg">
<meta name="twitter:card" content="summary_large_image">
{ld}<link rel="icon" href="/assets/{app[1] if app else 'icon.png'}">
<link rel="stylesheet" href="/assets/site.css?v=2">
</head>
<body class="t-{p}">
<header><div class="wrap">
  <a class="name" href="{url(p, l)}">{icon}{e(name)}</a>
  <nav>{first}<a href="#support">{U[l][1]}</a><details class="lang"><summary>{GLOBE}{LANGS[l][1]}</summary><ul>{menu}</ul></details></nav>
</div></header>
<main>
{main}
</main>
<footer><div class="wrap"><span>&copy; 2026 TinyGamer</span>{foot}</div><div class="wrap langs">{links}</div></footer>
{hint(p, l)}
</body>
</html>
'''
    path = ROOT + url(p, l) + 'index.html'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html)


def hero(l, h1, lead, img, p):
    return f'''<section class="hero"><div class="wrap">
  <div><h1>{e(h1)}</h1><p>{e(lead)}</p><a class="button" href="https://apps.apple.com/app/id{APP[p][0]}">{U[l][2]}</a></div>
  {img}
</div></section>'''


def sections(desc):
    """'HEADING\\ntext' paragraphs of an App Store description."""
    for part in desc.split('\n\n'):
        lines = part.split('\n')
        if len(lines) > 1 and not part.startswith('•'):
            yield lines[0], lines[1:]




def footer(l, priv, terms):
    return f'<a href="{priv}">{U[l][3]}</a><a href="{terms}">{U[l][4]}</a>'


def support(l, text):
    return f'<section class="wrap block" id="support"><h2>{U[l][1]}</h2><p class="lead">{text}</p></section>'


def mini(l):
    name, title, h1, few, all_, *cats = MINI[l]
    d, games = C['mini'][l], C['mini_games'][l]
    by = {g['id']: g for g in games}
    row = ''.join(f'<figure>{shot(f"mini/{l}/{i}.jpg", by[i]["title"])}<figcaption>{e(by[i]["title"])}</figcaption></figure>'
                  for i in ('solitaire', 'sudoku', 'mahjong', 'spice-shelf', 'checkers', 'block-puzzle'))
    s = list(sections(d['desc']))
    facts = ''.join(f'<div><h3>{e(HEAD[l][i])}</h3><p>{e(" ".join(s[k][1]))}</p></div>' for i, k in enumerate((0, 2, 4)))
    lists = ''.join(f'<h3 class="cat">{e(c)}</h3><ul class="list">' + ''.join(f'<li><b>{e(g["title"])}</b><span>{e(g["tag"])}</span></li>' for g in games if g['cat'] == k) + '</ul>'
                    for k, c in zip(('puzzle', 'board', 'word', 'arcade'), cats))
    links = (None, None, REFUND, MAIL)
    help_ = ''.join(f'<div><h3>{e(q)}</h3><p>{e(a, quote=False).format(k)}</p></div>' for (q, a), k in zip(HELP[l], links))
    page('mini', l, name, title, d['promo'], '\n'.join([
        hero(l, h1, d['desc'].split('\n\n')[0], shot(f'mini/{l}/hub.jpg', name, lazy=False), 'mini'),
        f'<section class="band"><div class="wrap"><h2>{e(few)}</h2><div class="row" style="--n:6">{row}</div></div></section>',
        f'<section class="wrap block"><div class="facts">{facts}</div></section>',
        f'<section class="wrap block"><h2>{e(all_)}</h2>{lists}</section>',
        f'<section class="wrap block" id="support"><h2>{U[l][1]}</h2><div class="facts two">{help_}</div></section>']),
        footer(l, '/games/tinygamer/privacy-policy.html', '/games/tinygamer/terms-of-service.html'))


# Free / Today's Box / No account, in sentence case
HEAD = {
 'en': ('All games are free', 'Today’s Box', 'No account, no Wi-Fi'), 'tr': ('Bütün oyunlar ücretsiz', 'Günün Kutusu', 'Hesap yok, Wi-Fi yok'),
 'de': ('Alle Spiele sind kostenlos', 'Box des Tages', 'Kein Konto, kein WLAN'), 'fr': ('Tous les jeux sont gratuits', 'Boîte du jour', 'Sans compte, sans Wi-Fi'),
 'es': ('Todos los juegos son gratis', 'Caja del día', 'Sin cuenta, sin Wi-Fi'), 'pt': ('Todos os jogos são grátis', 'Caixa do dia', 'Sem conta, sem Wi-Fi'),
 'ja': ('すべてのゲームが無料', '今日のボックス', 'アカウントもWi-Fiも不要'), 'ko': ('모든 게임이 무료', '오늘의 상자', '계정도 와이파이도 필요 없음'),
 'zh': ('所有游戏全部免费', '今日盒子', '无需账号，无需 Wi-Fi'), 'ar': ('جميع الألعاب مجانية', 'صندوق اليوم', 'بلا حساب وبلا واي فاي'),
}
PIX_HEAD = {
 'en': ('Swipe through your library', 'Find what takes up space (Pro)', 'Private by design', 'Pixnora Pro'),
 'tr': ('Arşivinde kaydırarak ilerle', 'Yerini ne yiyor, bul (Pro)', 'Gizlilik öncelikli', 'Pixnora Pro'),
 'de': ('Wische dich durch deine Mediathek', 'Finde, was Platz belegt (Pro)', 'Datenschutz von Anfang an', 'Pixnora Pro'),
 'fr': ('Parcourez votre photothèque', 'Trouvez ce qui prend de la place (Pro)', 'La confidentialité avant tout', 'Pixnora Pro'),
 'es': ('Recorre tu fototeca', 'Encuentra lo que ocupa espacio (Pro)', 'Privado por diseño', 'Pixnora Pro'),
 'pt': ('Percorra sua fototeca', 'Encontre o que ocupa espaço (Pro)', 'Privado por padrão', 'Pixnora Pro'),
 'ja': ('ライブラリをスワイプで整理', '容量を使っているものを見つける（Pro）', 'プライバシーを最優先', 'Pixnora Pro'),
 'ko': ('스와이프로 보관함 정리', '공간을 차지하는 항목 찾기 (Pro)', '처음부터 개인정보 보호', 'Pixnora Pro'),
 'zh': ('滑动浏览你的图库', '找出占用空间的内容（Pro）', '隐私优先', 'Pixnora Pro'),
}


def pounce(l):
    title, h1, n20, made, together, sounds = POUNCE[l]
    d = C['pounce'][l]
    lead, bullets, safe, ads = d['desc'].split('\n\n')
    b = [x[2:] for x in bullets.split('\n')]
    colon = '：' if '：' in b[0] else ':'
    names = [x.strip() for x in b[0].split(colon, 1)[1].replace('、', ',').replace('،', ',').replace('，', ',').split(',')]
    assert len(names) == 20, (l, names)
    alt = {'mouse': names[0], 'fish': names[6], 'feather': names[14], 'yarn': names[15]}
    wide = ''.join('<figure>' + shot(f'pounce/{k}.jpg', v, '', (900, 414)) + f'<figcaption>{e(up(v))}</figcaption></figure>' for k, v in alt.items())
    tr = '-tr' if l == 'tr' else ''
    page('pounce', l, 'Pounce Cat Game', title, d['promo'], '\n'.join([
        hero(l, h1, lead, shot(f'pounce/{l}/home.jpg', 'Pounce Cat Game', lazy=False), 'pounce'),
        f'<section class="band"><div class="wrap"><h2>{e(n20)}</h2><div class="wide">{wide}</div></div></section>',
        '<section class="wrap block"><ul class="list">' + ''.join(f'<li><b>{e(up(x))}</b></li>' for x in names) + '</ul></section>',
        f'<section class="wrap block split"><div><h2>{e(made)}</h2><ul class="bullets">' + ''.join(f'<li>{e(x)}</li>' for x in b[1:8]) + f'</ul></div>{shot(f"pounce/{l}/sounds.jpg", sounds)}</section>',
        f'<section class="wrap block"><h2>{e(together)}</h2><p class="lead">{e(safe)}</p><p class="lead">{e(ads)}</p></section>',
        support(l, U[l][9].format(MAIL))]),
        footer(l, f'/games/pounce/privacy{tr}.html', f'/games/pounce/terms{tr}.html'))


def up(s):
    return s[0].upper() + s[1:]


def pixnora(l):
    title, h1, look = PIX[l]
    d = C['pixnora'][l]
    s = list(sections(d['desc']))
    im = 'tr' if l == 'tr' else 'en'
    caps = [x.split(':')[0].split('：')[0].strip('• ').strip() for x in s[1][1]]
    row = ''.join(f'<figure>{shot(f"pixnora/{im}/{k}.jpg", c, size=(480, 1017))}<figcaption>{e(c)}</figcaption></figure>'
                  for k, c in zip(('home', 'videos', 'similar', 'months'), ['Pixnora', *caps]))
    H = PIX_HEAD[l]
    ul = lambda x: '<ul class="bullets">' + ''.join(f'<li>{e(i[2:])}</li>' for i in x) + '</ul>'
    page('pixnora', l, 'Pixnora', title, d['promo'], '\n'.join([
        hero(l, h1, d['desc'].split('\n\n')[1], shot(f'pixnora/{im}/swipe.jpg', 'Pixnora', size=(480, 1017), lazy=False), 'pixnora'),
        f'<section class="wrap block" style="padding-bottom:64px"><div class="facts two"><div><h2>{e(H[0])}</h2>{ul(s[0][1])}</div><div><h2>{e(H[1])}</h2>{ul(s[1][1])}</div></div></section>',
        f'<section class="band"><div class="wrap"><h2>{e(look)}</h2><div class="row" style="--n:4">{row}</div></div></section>',
        f'<section class="wrap block"><div class="facts two"><div><h2>{e(H[2])}</h2><p class="lead">{e(s[2][1][0])}</p></div><div><h2>{e(H[3])}</h2><p class="lead">{e(s[3][1][0])}</p></div></div></section>',
        f'<section class="wrap block" id="support"><h2>{U[l][1]}</h2><div class="facts two">' + ''.join(f'<div><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in PIX_HELP[l])
        + f'<div><h3>{e(HELP[l][2][0])}</h3><p>{e(HELP[l][2][1]).format(REFUND)}</p></div></div><p class="lead">{U[l][9].format(MAIL)}</p></section>']),
        footer(l, '/pixnora/privacy/' + ('tr.html' if l == 'tr' else ''), 'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'))


def home(l):
    u = U[l]
    cards = [('mini', 'mini', MINI[l][0], C['mini'][l]['promo'], f'mini/{l}/hub.jpg', (480, 1043)),
             ('pounce', 'pounce', 'Pounce Cat Game', C['pounce'][l]['promo'], f'pounce/{l}/home.jpg', (480, 1043)),
             ('pixnora', 'pixnora', C['pixnora'][l]['name'] if l != 'ar' else 'Pixnora', C['pixnora'][l]['promo'] if l != 'ar' else PIX_AR, f'pixnora/{"tr" if l == "tr" else "en"}/home.jpg', (480, 1017))]
    li = ''.join(f'''<li class="app {c}"><div class="about"><img class="icon" src="/assets/{APP[p][1]}" width="72" height="72" alt=""><h2>{e(n)}</h2><p>{e(t)}</p><a class="more" href="{url(p, l if l in langs(p) else 'en')}">{e(u[5].format(n.split(':')[0].split('：')[0].strip()))}</a></div>{shot(s, n, 'shot', z)}</li>
''' for p, c, n, t, s, z in cards)
    page('home', l, 'TinyGamer', u[6], u[8], f'''<div class="wrap"><section class="intro"><h1>{e(u[7])}</h1><p>{e(u[8])}</p></section>
<ul class="apps" id="apps">
{li}</ul>
<section class="contact" id="support"><h2>{u[1]}</h2><p>{u[9].format(MAIL)}</p></section></div>''')


for l in LANGS:
    home(l), mini(l), pounce(l)
    if l != 'ar':
        pixnora(l)
items = ''
for p in BASE:
    for l in langs(p):
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{LANGS[x][0]}" href="{SITE}{url(p, x)}"/>' for x in langs(p))
        items += f'<url><loc>{SITE}{url(p, l)}</loc><lastmod>{date.today()}</lastmod>{alt}<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{url(p, "en")}"/></url>\n'
open(f'{ROOT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + items + '</urlset>\n')
open(f'{ROOT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n')
print(items.count('<loc>'), 'pages')

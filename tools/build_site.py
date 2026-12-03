import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "trlmobilesoftware@gmail.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

T = {
    "en": dict(
        lang="en", other="es", other_label="Español", prefix="",
        support="Support", privacy="Privacy", terms="Terms", contact="Contact", skip="Skip to content",
        home_title="Math Dungeon — Arithmetic adventure",
        home_desc="Solve + − × questions by walking to the right chest in ten dungeons. For iPhone and iPad.",
        eyebrow="Ten dungeons. Ten villains.",
        h1="Math that<br>moves.",
        intro="Steer your hero through a maze and walk into the chest with the right answer. Addition, subtraction and multiplication, against the clock.",
        cta="Game support",
        note="For iPhone and iPad · Currently in testing",
        f1h="Hold to move", f1p="Follow your finger through each maze. Lift to stop.",
        f2h="Find the answer", f2p="Four chests, one correct answer. Wrong chests cost a heart.",
        f3h="Earn heroes", f3p="Every 100 correct answers unlocks a new mathematician-inspired hero.",
        shot_alt="A Math Dungeon maze with four answer chests and the question 9 + 9",
        title_alt="Two young heroes in a torch-lit dungeon library",
        cta_watch="Watch it play",
        watch_eyebrow="Real gameplay", watch_h2="Read. Run. Open the right chest.",
        watch_p="Ten correct answers beat each dungeon’s villain. Every question shuffles the chests.",
        video_label="Math Dungeon gameplay: the hero walks to the chest with the right answer",
        demo_label="Example question", demo_correct="+1",
        gallery_eyebrow="Ten dungeons", gallery_h2="A new world every level.",
        pass_eyebrow="Math Dungeon Pass", pass_h2="Two dungeons free. Eight more with the pass.",
        pass_p="Monthly, yearly or lifetime. No ads, no accounts.",
        dungeons=["The Mossy Keep", "Copperwood Hollow", "Frostbite Hall", "The Crystal Library", "Clockwork Catacombs", "The Sunken Archive", "Ember Citadel", "Moonlit Observatory", "The Thunder Vault", "The Golden Sanctum"],
        villains=["Count Calcula", "Baron von Minus", "Multipli-Khan", "Lady Divi-Doom", "Doctor Decimor", "Sir Subtracto", "Madame Modulo", "Prime Slime", "The Hexponent", "Lord Equals"],
        # support
        support_title="Support — Math Dungeon", support_desc="How to play, progress and the Math Dungeon Pass.",
        support_eyebrow="Help for players and parents", support_h1="Game support",
        support_body=f"""
<h2>How to play</h2><p>Hold a finger in the maze to move your hero toward it. Drag to steer and lift to stop. Solve the question at the top and walk into the chest with the right answer. Ten correct answers defeat the dungeon’s villain. Wrong chests, timeouts and minions cost one of three hearts.</p>
<h2>Your progress</h2><p>Correct answers, heroes and settings are saved on your device. There is no player account or sync between devices. Deleting the app can delete its progress. The game plays offline.</p>
<h2>Math Dungeon Pass</h2><p>Dungeons 1 and 2 are free. The Math Dungeon Pass unlocks dungeons 3 to 10. Choose monthly, yearly or lifetime after clearing dungeon 2. Prices and availability come from the App Store. See <a href="terms.html">Terms</a> for renewal details.</p>
<p>Already purchased? Use <strong>Settings → Restore purchases</strong> (or Restore on the purchase screen) with the same Apple Account and an internet connection. Manage or cancel a subscription in your Apple Account’s subscription settings. Lifetime is a one-time purchase.</p>
<p>In TestFlight, purchases use Apple’s sandbox and do not charge real money. Test purchases do not carry over to the App Store.</p>
<h2>Ask for help</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>. Include your device model, iOS version and app version. Please do not send passwords, payment-card details or children’s personal information.</p>
<p>Developer: Tomás Ruiz López.</p>""",
        # privacy
        privacy_title="Privacy — Math Dungeon", privacy_desc="What Math Dungeon stores, what RevenueCat and Apple process, and your choices.",
        privacy_eyebrow="Effective 2 December 2026", privacy_h1="Privacy",
        privacy_body=f"""
<p>Math Dungeon is an arithmetic game by Tomás Ruiz López. It has no player account, advertising, analytics, chat or social features, and it does not track you across apps or websites.</p>
<h2>On your device</h2><p>Correct-answer totals, unlocked heroes, the selected hero, language and sound settings stay on your device. They are not sent to us or to any third party. Your device’s backup settings may include this local data.</p>
<h2>Purchases</h2><p>Apple processes payments; we never receive payment-card details. <a href="https://www.revenuecat.com/privacy/">RevenueCat</a> verifies purchase history and subscription status using an anonymous app identifier, to provide and restore the Math Dungeon Pass and to understand purchase performance. Automatic device-identifier collection in RevenueCat is turned off, and the anonymous identifier is not linked to your name, email or an advertising identifier. See also <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>.</p>
<p>A network connection is needed only to load prices, buy, restore or refresh purchase status. Purchases stay associated with the Apple Account that made them.</p>
<h2>Children and families</h2><p>We do not ask anyone, including children, for a name, email, date of birth, photos or location. Parents and guardians can control purchases with Apple’s Screen Time and Ask to Buy. If you believe a child’s personal information was sent to us, contact us and we will delete what we hold.</p>
<h2>Your choices and rights</h2><p>Deleting the app removes its local data, subject to device backups. It does not cancel a subscription or delete records held by Apple or RevenueCat, which keep them under their own policies, for example to restore purchases, prevent fraud or meet legal obligations.</p>
<p>Contact us to request access, correction or deletion of personal information under our control, or to raise a concern. Depending on where you live, you may also have rights to object, restrict processing, request portability or complain to a data-protection authority. Never send passwords or payment-card details.</p>
<h2>Support, testing and this website</h2><p>If you email us, we use your address and message only to answer you and keep them only as long as needed. TestFlight testing is also covered by Apple’s TestFlight privacy information. This website has no advertising, analytics, tracking scripts or third-party fonts. GitHub Pages hosts it and may process technical data such as IP addresses for hosting and security; see <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>.</p>
<h2>Contact and updates</h2><p>Tomás Ruiz López · <a href="mailto:{EMAIL}">{EMAIL}</a></p><p>We will update this page when the game’s data practices change. The date above identifies the current version.</p>""",
        # terms
        terms_title="Terms — Math Dungeon", terms_desc="License, Math Dungeon Pass plans, renewals, restores and refunds.",
        terms_eyebrow="Effective 2 December 2026", terms_h1="Terms of use",
        terms_body=f"""
<p>Math Dungeon is licensed under <a href="{EULA}">Apple’s Standard Licensed Application End User License Agreement</a>. This page explains the optional Math Dungeon Pass.</p>
<h2>Math Dungeon Pass</h2><p>Dungeons 1 and 2 are free. The pass unlocks dungeons 3 to 10. Monthly and yearly subscriptions unlock them for each paid period. Lifetime unlocks them with a one-time, non-consumable purchase. Every plan gives the same access.</p>
<p>The app shows Apple’s localized price and billing period before you confirm. Availability, currency and taxes depend on your storefront. No free trial is currently offered.</p>
<h2>Subscriptions renew automatically</h2><p>Payment is charged to your Apple Account at confirmation. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period. Your account is charged for renewal within 24 hours before the period ends. Manage or cancel subscriptions in your Apple Account settings. Deleting the app does not cancel a subscription.</p>
<h2>Restore and refunds</h2><p>Use Settings → Restore purchases with the same Apple Account and an internet connection. Apple handles refund requests through <a href="https://reportaproblem.apple.com/">Report a Problem</a>. Access ends after a refund, revocation or subscription expiration.</p>
<p>For help, visit <a href="support.html">Support</a>. For data practices, read the <a href="privacy.html">Privacy policy</a>.</p>""",
    ),
    "es": dict(
        lang="es", other="en", other_label="English", prefix="../",
        support="Ayuda", privacy="Privacidad", terms="Términos", contact="Contacto", skip="Ir al contenido",
        home_title="Math Dungeon — Aventura de cálculo",
        home_desc="Resuelve sumas, restas y multiplicaciones llegando al cofre correcto en diez mazmorras. Para iPhone y iPad.",
        eyebrow="Diez mazmorras. Diez villanos.",
        h1="Matemáticas<br>en marcha.",
        intro="Guía a tu héroe por el laberinto y entra en el cofre con la respuesta correcta. Sumas, restas y multiplicaciones contra el reloj.",
        cta="Ayuda del juego",
        note="Para iPhone y iPad · En pruebas",
        f1h="Mantén para moverte", f1p="Sigue tu dedo por cada laberinto. Levántalo para parar.",
        f2h="Encuentra la respuesta", f2p="Cuatro cofres, una respuesta correcta. Los errores cuestan una vida.",
        f3h="Gana héroes", f3p="Cada 100 aciertos desbloqueas un nuevo héroe inspirado en matemáticos.",
        shot_alt="Un laberinto de Math Dungeon con cuatro cofres y la pregunta 9 + 9",
        title_alt="Dos jóvenes héroes en una biblioteca de mazmorra iluminada con antorchas",
        cta_watch="Míralo en acción",
        watch_eyebrow="Partida real", watch_h2="Lee. Corre. Abre el cofre correcto.",
        watch_p="Diez aciertos vencen al villano de cada mazmorra. Cada pregunta baraja los cofres.",
        video_label="Partida de Math Dungeon: el héroe camina hasta el cofre con la respuesta correcta",
        demo_label="Pregunta de ejemplo", demo_correct="+1",
        gallery_eyebrow="Diez mazmorras", gallery_h2="Un mundo nuevo en cada nivel.",
        pass_eyebrow="Pase Math Dungeon", pass_h2="Dos mazmorras gratis. Ocho más con el pase.",
        pass_p="Mensual, anual o de por vida. Sin anuncios ni cuentas.",
        dungeons=["La fortaleza musgosa", "El bosque de cobre", "El salón de escarcha", "La biblioteca de cristal", "Las catacumbas mecánicas", "El archivo sumergido", "La ciudadela de brasas", "El observatorio lunar", "La bóveda del trueno", "El santuario dorado"],
        villains=["Conde Cálcula", "Barón Menos", "Multipli-Kan", "Dama Divi-Mal", "Doctor Décimor", "Don Sustracto", "Madame Módulo", "Primo Baboso", "El Hexponente", "Señor Igualador"],
        support_title="Ayuda — Math Dungeon", support_desc="Cómo jugar, progreso y el Pase Math Dungeon.",
        support_eyebrow="Ayuda para jugadores y familias", support_h1="Ayuda del juego",
        support_body=f"""
<h2>Cómo jugar</h2><p>Mantén el dedo en el laberinto para que tu héroe avance hacia él. Arrastra para girar y levanta el dedo para parar. Resuelve la operación de arriba y entra en el cofre con la respuesta correcta. Diez aciertos vencen al villano de la mazmorra. Los cofres incorrectos, agotar el tiempo y los esbirros cuestan una de tus tres vidas.</p>
<h2>Tu progreso</h2><p>Los aciertos, los héroes y los ajustes se guardan en tu dispositivo. No hay cuenta de jugador ni sincronización entre dispositivos. Borrar la app puede borrar su progreso. El juego funciona sin conexión.</p>
<h2>Pase Math Dungeon</h2><p>Las mazmorras 1 y 2 son gratis. El Pase Math Dungeon desbloquea las mazmorras 3 a 10. Elige mensual, anual o de por vida al superar la mazmorra 2. Los precios y la disponibilidad los indica el App Store. Consulta los <a href="terms.html">Términos</a> para ver cómo se renueva.</p>
<p>¿Ya lo compraste? Usa <strong>Ajustes → Restaurar compras</strong> (o Restaurar en la pantalla de compra) con la misma cuenta de Apple y conexión a internet. Gestiona o cancela una suscripción en los ajustes de suscripciones de tu cuenta de Apple. De por vida es un pago único.</p>
<p>En TestFlight, las compras usan el entorno de pruebas de Apple y no cobran dinero real. Las compras de prueba no pasan al App Store.</p>
<h2>Pide ayuda</h2><p>Escribe a <a href="mailto:{EMAIL}">{EMAIL}</a>. Indica el modelo de dispositivo, la versión de iOS y la versión de la app. No envíes contraseñas, datos de tarjetas ni información personal de menores.</p>
<p>Desarrollador: Tomás Ruiz López.</p>""",
        privacy_title="Privacidad — Math Dungeon", privacy_desc="Qué guarda Math Dungeon, qué tratan RevenueCat y Apple, y tus opciones.",
        privacy_eyebrow="Vigente desde el 2 de diciembre de 2026", privacy_h1="Privacidad",
        privacy_body=f"""
<p>Math Dungeon es un juego de cálculo de Tomás Ruiz López. No tiene cuenta de jugador, publicidad, analítica, chat ni funciones sociales, y no te rastrea entre apps o sitios web.</p>
<h2>En tu dispositivo</h2><p>El total de aciertos, los héroes desbloqueados, el héroe elegido, el idioma y los ajustes de sonido se quedan en tu dispositivo. No se envían a nosotros ni a terceros. Las copias de seguridad de tu dispositivo pueden incluir estos datos.</p>
<h2>Compras</h2><p>Apple procesa los pagos; nunca recibimos datos de tarjetas. <a href="https://www.revenuecat.com/privacy/">RevenueCat</a> verifica el historial de compras y el estado de la suscripción mediante un identificador anónimo de la app, para ofrecer y restaurar el Pase Math Dungeon y conocer el rendimiento de las compras. La recogida automática de identificadores del dispositivo en RevenueCat está desactivada, y el identificador anónimo no se vincula a tu nombre, correo ni identificador publicitario. Consulta también la <a href="https://www.apple.com/es/legal/privacy/">política de privacidad de Apple</a>.</p>
<p>Solo se necesita conexión para cargar precios, comprar, restaurar o actualizar el estado de la compra. Las compras quedan asociadas a la cuenta de Apple que las hizo.</p>
<h2>Menores y familias</h2><p>No pedimos a nadie, tampoco a menores, nombre, correo, fecha de nacimiento, fotos ni ubicación. Madres, padres y tutores pueden controlar las compras con Tiempo de uso y Solicitar la compra de Apple. Si crees que nos han enviado datos personales de un menor, escríbenos y borraremos lo que tengamos.</p>
<h2>Tus opciones y derechos</h2><p>Borrar la app elimina sus datos locales, salvo las copias de seguridad del dispositivo. No cancela una suscripción ni borra los registros de Apple o RevenueCat, que los conservan según sus propias políticas, por ejemplo para restaurar compras, prevenir fraudes o cumplir obligaciones legales.</p>
<p>Escríbenos para solicitar el acceso, la rectificación o la supresión de los datos personales que controlemos, o para plantear cualquier duda. Según dónde vivas, también puedes tener derecho a oponerte, limitar el tratamiento, solicitar la portabilidad o reclamar ante una autoridad de protección de datos. Nunca envíes contraseñas ni datos de tarjetas.</p>
<h2>Ayuda, pruebas y este sitio</h2><p>Si nos escribes, usamos tu dirección y tu mensaje solo para responderte y los conservamos solo el tiempo necesario. Las pruebas en TestFlight también se rigen por la información de privacidad de TestFlight de Apple. Este sitio no tiene publicidad, analítica, scripts de seguimiento ni fuentes de terceros. Lo aloja GitHub Pages, que puede tratar datos técnicos como direcciones IP por motivos de alojamiento y seguridad; consulta la <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">declaración de privacidad de GitHub</a>.</p>
<h2>Contacto y cambios</h2><p>Tomás Ruiz López · <a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Actualizaremos esta página cuando cambie el tratamiento de datos del juego. La fecha de arriba identifica la versión vigente.</p>""",
        terms_title="Términos — Math Dungeon", terms_desc="Licencia, planes del Pase Math Dungeon, renovaciones, restauración y reembolsos.",
        terms_eyebrow="Vigentes desde el 2 de diciembre de 2026", terms_h1="Términos de uso",
        terms_body=f"""
<p>Math Dungeon se licencia según el <a href="{EULA}">Contrato de licencia de usuario final estándar de Apple</a>. Esta página explica el Pase Math Dungeon, que es opcional.</p>
<h2>Pase Math Dungeon</h2><p>Las mazmorras 1 y 2 son gratis. El pase desbloquea las mazmorras 3 a 10. Las suscripciones mensual y anual las desbloquean durante cada periodo pagado. De por vida las desbloquea con un pago único no consumible. Todos los planes dan el mismo acceso.</p>
<p>La app muestra el precio y el periodo de facturación de Apple en tu moneda antes de confirmar. La disponibilidad, la moneda y los impuestos dependen de tu tienda. Actualmente no hay prueba gratuita.</p>
<h2>Las suscripciones se renuevan automáticamente</h2><p>El pago se carga en tu cuenta de Apple al confirmar. Las suscripciones se renuevan automáticamente salvo que las canceles al menos 24 horas antes de que termine el periodo actual. La renovación se cobra en las 24 horas previas al final del periodo. Gestiona o cancela las suscripciones en los ajustes de tu cuenta de Apple. Borrar la app no cancela la suscripción.</p>
<h2>Restauración y reembolsos</h2><p>Usa Ajustes → Restaurar compras con la misma cuenta de Apple y conexión a internet. Apple gestiona las solicitudes de reembolso en <a href="https://reportaproblem.apple.com/">Notificar un problema</a>. El acceso termina tras un reembolso, una revocación o el vencimiento de la suscripción.</p>
<p>Si necesitas ayuda, visita <a href="support.html">Ayuda</a>. Para el tratamiento de datos, lee la <a href="privacy.html">Política de privacidad</a>.</p>""",
    ),
}


def page(t, file, title, desc, main):
    p = t["prefix"]
    alt_href = ("es/" if t["lang"] == "en" else "../") + file
    return f"""<!doctype html>
<html lang="{t['lang']}" class="no-js"><head><script>document.documentElement.className="js"</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#101e26"><link rel="icon" href="{p}assets/icon.png"><link rel="alternate" hreflang="{t['other']}" href="{alt_href}"><link rel="stylesheet" href="{p}style.css"></head><body><a class="skip" href="#main">{t['skip']}</a><nav aria-label="Main"><a class="brand" href="index.html"><img src="{p}assets/icon.png" width="44" height="44" alt="">Math Dungeon</a><div class="links"><a href="support.html">{t['support']}</a><a href="privacy.html">{t['privacy']}</a><a href="{alt_href}" hreflang="{t['other']}" lang="{t['other']}">{t['other_label']}</a></div></nav><main id="main">{main}</main><footer><span>© 2026 Tomás Ruiz López</span><div class="links"><a href="terms.html">{t['terms']}</a><a href="privacy.html">{t['privacy']}</a><a href="mailto:{EMAIL}">{t['contact']}</a></div></footer><script src="{p}site.js" defer></script></body></html>
"""


def article(eyebrow, h1, body):
    return f'<article class="paper"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1>{body}</article>'


for code, t in T.items():
    out = ROOT if code == "en" else os.path.join(ROOT, "es")
    p = t["prefix"]
    glyphs = "".join(f'<span style="--x:{x}%;--d:{d}s;--t:{t2}s">{g}</span>' for g, x, d, t2 in
                     [("+", 6, 0, 14), ("×", 18, 3, 17), ("−", 31, 6, 15), ("=", 44, 1.5, 19), ("?", 57, 8, 16), ("+", 69, 4.5, 18), ("×", 82, 10, 15), ("÷", 93, 7, 20)])
    tiles = "".join(f'<figure class="tile"><img src="{p}assets/dungeons/d{i + 1:02d}.jpg" width="720" height="388" alt="" loading="lazy"><figcaption><b>{i + 1:02d}</b> {d}<span>{v}</span></figcaption></figure>'
                    for i, (d, v) in enumerate(zip(t["dungeons"], t["villains"])))
    home = f"""<section class="hero"><div class="glyphs" aria-hidden="true">{glyphs}</div><div class="hero-copy"><p class="eyebrow rise">{t['eyebrow']}</p><h1 class="rise">{t['h1']}</h1><p class="intro rise">{t['intro']}</p><div class="rise"><a class="button" href="#watch">▶ {t['cta_watch']}</a></div><p class="note rise">{t['note']}</p></div><div class="art-wrap"><img class="art" src="{p}assets/title.jpg" width="1400" height="933" alt="{t['title_alt']}"><span class="glow" aria-hidden="true"></span></div></section>
<section class="watch reveal" id="watch"><p class="eyebrow">{t['watch_eyebrow']}</p><h2 class="big">{t['watch_h2']}</h2><p class="lede">{t['watch_p']}</p><div class="device"><video src="{p}assets/gameplay.mp4" poster="{p}assets/gameplay.jpg" width="1280" height="684" autoplay muted loop playsinline preload="metadata" aria-label="{t['video_label']}"></video></div></section>
<section class="features"><div class="reveal"><span class="icon" aria-hidden="true"><i class="finger"></i></span><h2>{t['f1h']}</h2><p>{t['f1p']}</p></div><div class="reveal"><div class="demo" aria-label="{t['demo_label']}" role="img"><p class="demo-q">7 × 8 = ?</p><div class="chests"><span>54</span><span>56</span><span>48</span><span>63</span></div><p class="demo-plus" aria-hidden="true">{t['demo_correct']}</p></div><h2>{t['f2h']}</h2><p>{t['f2p']}</p></div><div class="reveal"><span class="icon" aria-hidden="true"><i class="hearts">♥ ♥ ♥</i></span><h2>{t['f3h']}</h2><p>{t['f3p']}</p></div></section>
<section class="gallery reveal"><p class="eyebrow">{t['gallery_eyebrow']}</p><h2 class="big">{t['gallery_h2']}</h2><div class="marquee"><div class="track">{tiles}<div class="dup" aria-hidden="true">{tiles}</div></div></div></section>
<section class="pass reveal"><p class="eyebrow">{t['pass_eyebrow']}</p><h2 class="big">{t['pass_h2']}</h2><p class="lede">{t['pass_p']}</p><div class="doors" aria-hidden="true">{"".join(f'<span class="{"open" if i < 2 else ""}">{i + 1}</span>' for i in range(10))}</div></section>"""
    pages = {
        "index.html": (t["home_title"], t["home_desc"], home),
        "support.html": (t["support_title"], t["support_desc"], article(t["support_eyebrow"], t["support_h1"], t["support_body"])),
        "privacy.html": (t["privacy_title"], t["privacy_desc"], article(t["privacy_eyebrow"], t["privacy_h1"], t["privacy_body"])),
        "terms.html": (t["terms_title"], t["terms_desc"], article(t["terms_eyebrow"], t["terms_h1"], t["terms_body"])),
    }
    for name, (title, desc, main) in pages.items():
        with open(os.path.join(out, name), "w") as f:
            f.write(page(t, name, title, desc, main))
print("ok")

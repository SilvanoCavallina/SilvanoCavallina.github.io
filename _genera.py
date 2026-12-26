# Genera le pagine del sito di Catombera (GitHub Pages).
# Uso: python3 _genera.py EMAIL
import sys, os, html

EMAIL = sys.argv[1] if len(sys.argv) > 1 else ""
ISSUES = "https://github.com/SilvanoCavallina/SilvanoCavallina.github.io/issues/new"
SEGNALA = {"it":"Segnala un problema o fai una domanda","en":"Report a problem or ask a question","de":"Problem melden oder Frage stellen","fr":"Signaler un problème ou poser une question","es":"Informar de un problema o hacer una pregunta","pt-PT":"Comunicar um problema ou fazer uma pergunta","nl":"Meld een probleem of stel een vraag"}
def contatto_html(l, t):
    if EMAIL:
        return f'<strong>{esc(t["contatto"])}:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a>'
    return f'<a href="{ISSUES}">{esc(SEGNALA[l])}</a> (GitHub)'
DATA = {"it": "26 dicembre 2026", "en": "December 26, 2026", "de": "26. Dezember 2026",
        "fr": "26 décembre 2026", "es": "26 de diciembre de 2026", "pt-PT": "26 de dezembro de 2026",
        "nl": "26 december 2026"}
NOMI = {"it": "Italiano", "en": "English", "de": "Deutsch", "fr": "Français", "es": "Español",
        "pt-PT": "Português", "nl": "Nederlands"}
LINGUE = list(NOMI)

# ---------------------------------------------------------------- testi
T = {
"it": dict(
  nav=("Catombera", "Assistenza", "Privacy"),
  tag="Le tue finanze personali, semplici e private.",
  home=[
    "Catombera è un'app per iPhone e Apple Watch per tenere in ordine conti, spese, entrate, budget e scadenze.",
    "Fotografa uno scontrino e Catombera compila da sola importo, data ed esercente. Tutto avviene sul tuo telefono.",
    "Nessuna pubblicità, nessun tracciamento. I tuoi dati restano sul tuo dispositivo e nel tuo iCloud.",
  ],
  sup_t="Assistenza",
  sup_intro="Hai una domanda o un problema? Scrivici: rispondiamo di solito entro pochi giorni.",
  contatto="Email",
  faq=[
    ("Dove sono salvati i miei dati?", "Sul tuo iPhone e, se iCloud è attivo, nel tuo iCloud privato. Lo sviluppatore non può vederli."),
    ("Come sincronizzo iPhone e altri dispositivi?", "Accedi con lo stesso Apple Account e attiva iCloud per Catombera nelle Impostazioni di iOS."),
    ("Come faccio una copia di sicurezza?", "In Impostazioni › Copia e ripristino puoi creare una copia in iCloud Drive ed esportare i movimenti in CSV."),
    ("Come leggo uno scontrino?", "Nel nuovo movimento tocca Scansiona o Libreria: Catombera legge totale, data ed esercente sul dispositivo."),
    ("Come ripristino un acquisto di Catombera Pro?", "Apri Catombera Pro e tocca Ripristina acquisti, con lo stesso Apple Account usato per l'acquisto."),
    ("Come annullo l'abbonamento?", "Impostazioni di iOS › il tuo nome › Abbonamenti › Catombera Pro. L'abbonamento è gestito da Apple."),
  ],
  faq_t="Domande frequenti",
  pri_t="Informativa sulla privacy",
  agg="Ultimo aggiornamento",
  pri=[
    ("In breve", "Catombera non raccoglie dati personali. Lo sviluppatore non riceve, non vede e non vende i tuoi dati. Non ci sono pubblicità, statistiche d'uso né tracciamento."),
    ("Dove restano i tuoi dati", "Conti, movimenti, budget, scontrini e impostazioni sono salvati sul tuo dispositivo. Se attivi iCloud, vengono sincronizzati nel tuo database iCloud privato e, se lo scegli, copiati nella tua cartella di iCloud Drive. Questi servizi sono gestiti da Apple secondo la sua informativa; lo sviluppatore non vi ha accesso."),
    ("Fotocamera e foto", "La fotocamera e le foto che scegli servono solo per leggere gli scontrini. Il testo viene letto sul dispositivo e l'immagine resta allegata al movimento, nei tuoi dati."),
    ("Face ID", "Il blocco con Face ID o codice usa le funzioni di sicurezza di iOS. Catombera non riceve né conserva dati biometrici."),
    ("Cambi delle valute", "Se usi valute estere, l'app scarica i tassi di cambio da servizi pubblici (Frankfurter / Banca Centrale Europea e currency-api). Viene richiesto solo il tasso; nessun tuo dato viene inviato. Come per ogni connessione internet, questi servizi possono vedere l'indirizzo IP."),
    ("Logo dei conti", "Se scrivi l'indirizzo di un sito in un conto e tocchi \"Usa il logo del sito\", l'app scarica l'icona da quel sito, e solo in quel momento. Non viene inviato nessun tuo dato, né al sito né allo sviluppatore; come per ogni connessione internet, il sito può vedere l'indirizzo IP. Il logo resta nei tuoi dati."),
    ("Acquisti", "Abbonamenti e acquisti sono gestiti da Apple tramite l'App Store. Lo sviluppatore non riceve i tuoi dati di pagamento."),
    ("Apple Watch, widget, Siri e notifiche", "Funzionano sul tuo dispositivo: l'iPhone invia i riepiloghi al tuo Apple Watch e ai widget, e i promemoria sono notifiche locali."),
    ("Minori", "Catombera non è rivolta in modo specifico ai minori e non raccoglie dati di nessuno."),
    ("Cancellazione dei dati", "Puoi cancellare i dati dall'app o eliminando l'app; i dati in iCloud si gestiscono da Impostazioni di iOS › il tuo nome › iCloud."),
    ("Modifiche", "Se questa informativa cambia, la nuova versione sarà pubblicata su questa pagina con la data aggiornata."),
    ("Titolare e contatti", "Silvano Cavallina, sviluppatore di Catombera."),
  ]),
"en": dict(
  nav=("Catombera", "Support", "Privacy"),
  tag="Your personal finances, simple and private.",
  home=[
    "Catombera is an iPhone and Apple Watch app to keep accounts, expenses, income, budgets and due dates in order.",
    "Take a photo of a receipt and Catombera fills in the amount, date and store by itself. Everything happens on your phone.",
    "No ads, no tracking. Your data stays on your device and in your iCloud.",
  ],
  sup_t="Support",
  sup_intro="Have a question or a problem? Write to us: we usually reply within a few days.",
  contatto="Email",
  faq=[
    ("Where is my data stored?", "On your iPhone and, if iCloud is on, in your private iCloud. The developer cannot see it."),
    ("How do I sync my devices?", "Sign in with the same Apple Account and turn on iCloud for Catombera in iOS Settings."),
    ("How do I make a backup?", "In Settings › Backup and restore you can create a copy in iCloud Drive and export transactions to CSV."),
    ("How do I scan a receipt?", "In a new transaction tap Scan or Library: Catombera reads the total, date and store on the device."),
    ("How do I restore a Catombera Pro purchase?", "Open Catombera Pro and tap Restore purchases, using the same Apple Account you bought with."),
    ("How do I cancel my subscription?", "iOS Settings › your name › Subscriptions › Catombera Pro. The subscription is managed by Apple."),
  ],
  faq_t="Frequently asked questions",
  pri_t="Privacy Policy",
  agg="Last updated",
  pri=[
    ("In short", "Catombera does not collect personal data. The developer does not receive, see or sell your data. There are no ads, no usage analytics and no tracking."),
    ("Where your data stays", "Accounts, transactions, budgets, receipts and settings are stored on your device. If you turn on iCloud, they are synced to your private iCloud database and, if you choose, copied to your iCloud Drive folder. These services are run by Apple under its privacy policy; the developer has no access to them."),
    ("Camera and photos", "The camera and the photos you pick are used only to read receipts. The text is read on the device and the image stays attached to the transaction, in your data."),
    ("Face ID", "The Face ID or passcode lock uses iOS security features. Catombera does not receive or store biometric data."),
    ("Exchange rates", "If you use foreign currencies, the app downloads exchange rates from public services (Frankfurter / European Central Bank and currency-api). Only the rate is requested; none of your data is sent. As with any internet connection, these services can see your IP address."),
    ("Account logos", "If you type a website address in an account and tap \"Use the website's logo\", the app downloads the icon from that website, and only at that moment. None of your data is sent, neither to the website nor to the developer; as with any internet connection, the website can see your IP address. The logo stays in your data."),
    ("Purchases", "Subscriptions and purchases are handled by Apple through the App Store. The developer does not receive your payment details."),
    ("Apple Watch, widgets, Siri and notifications", "They work on your devices: the iPhone sends summaries to your Apple Watch and widgets, and reminders are local notifications."),
    ("Children", "Catombera is not specifically directed at children and does not collect anyone's data."),
    ("Deleting your data", "You can delete data in the app or by deleting the app; iCloud data is managed in iOS Settings › your name › iCloud."),
    ("Changes", "If this policy changes, the new version will be published on this page with an updated date."),
    ("Controller and contact", "Silvano Cavallina, developer of Catombera."),
  ]),
"de": dict(
  nav=("Catombera", "Support", "Datenschutz"),
  tag="Deine persönlichen Finanzen, einfach und privat.",
  home=[
    "Catombera ist eine App für iPhone und Apple Watch, um Konten, Ausgaben, Einnahmen, Budgets und Fälligkeiten im Blick zu behalten.",
    "Fotografiere einen Beleg und Catombera trägt Betrag, Datum und Händler selbst ein. Alles geschieht auf deinem Telefon.",
    "Keine Werbung, kein Tracking. Deine Daten bleiben auf deinem Gerät und in deiner iCloud.",
  ],
  sup_t="Support",
  sup_intro="Hast du eine Frage oder ein Problem? Schreib uns: Wir antworten meist innerhalb weniger Tage.",
  contatto="E-Mail",
  faq=[
    ("Wo werden meine Daten gespeichert?", "Auf deinem iPhone und, wenn iCloud aktiv ist, in deiner privaten iCloud. Der Entwickler kann sie nicht sehen."),
    ("Wie synchronisiere ich meine Geräte?", "Melde dich mit demselben Apple Account an und aktiviere iCloud für Catombera in den iOS-Einstellungen."),
    ("Wie erstelle ich eine Sicherung?", "Unter Einstellungen › Sichern und Wiederherstellen kannst du eine Kopie in iCloud Drive anlegen und Buchungen als CSV exportieren."),
    ("Wie lese ich einen Beleg ein?", "Tippe in einer neuen Buchung auf Scannen oder Mediathek: Catombera liest Summe, Datum und Händler auf dem Gerät."),
    ("Wie stelle ich einen Kauf von Catombera Pro wieder her?", "Öffne Catombera Pro und tippe auf Käufe wiederherstellen – mit demselben Apple Account wie beim Kauf."),
    ("Wie kündige ich das Abo?", "iOS-Einstellungen › dein Name › Abonnements › Catombera Pro. Das Abo wird von Apple verwaltet."),
  ],
  faq_t="Häufige Fragen",
  pri_t="Datenschutzerklärung",
  agg="Zuletzt aktualisiert",
  pri=[
    ("Kurz gesagt", "Catombera erhebt keine personenbezogenen Daten. Der Entwickler erhält, sieht und verkauft deine Daten nicht. Es gibt keine Werbung, keine Nutzungsstatistiken und kein Tracking."),
    ("Wo deine Daten bleiben", "Konten, Buchungen, Budgets, Belege und Einstellungen werden auf deinem Gerät gespeichert. Wenn du iCloud aktivierst, werden sie mit deiner privaten iCloud-Datenbank synchronisiert und auf Wunsch in deinen iCloud-Drive-Ordner kopiert. Diese Dienste betreibt Apple gemäß seiner Datenschutzrichtlinie; der Entwickler hat keinen Zugriff."),
    ("Kamera und Fotos", "Die Kamera und die von dir gewählten Fotos dienen nur zum Lesen von Belegen. Der Text wird auf dem Gerät gelesen und das Bild bleibt an der Buchung, in deinen Daten."),
    ("Face ID", "Die Sperre mit Face ID oder Code nutzt die Sicherheitsfunktionen von iOS. Catombera erhält und speichert keine biometrischen Daten."),
    ("Wechselkurse", "Wenn du Fremdwährungen nutzt, lädt die App Wechselkurse von öffentlichen Diensten (Frankfurter / Europäische Zentralbank und currency-api). Abgefragt wird nur der Kurs; keine deiner Daten wird gesendet. Wie bei jeder Internetverbindung können diese Dienste die IP-Adresse sehen."),
    ("Logos der Konten", "Wenn du bei einem Konto eine Website-Adresse eingibst und auf \"Logo der Website verwenden\" tippst, lädt die App das Symbol von dieser Website, und nur in diesem Moment. Keine deiner Daten wird gesendet, weder an die Website noch an den Entwickler; wie bei jeder Internetverbindung kann die Website die IP-Adresse sehen. Das Logo bleibt in deinen Daten."),
    ("Käufe", "Abos und Käufe werden von Apple über den App Store abgewickelt. Der Entwickler erhält keine Zahlungsdaten."),
    ("Apple Watch, Widgets, Siri und Mitteilungen", "Sie funktionieren auf deinen Geräten: Das iPhone sendet Übersichten an deine Apple Watch und die Widgets, Erinnerungen sind lokale Mitteilungen."),
    ("Kinder", "Catombera richtet sich nicht speziell an Kinder und erhebt von niemandem Daten."),
    ("Löschen der Daten", "Du kannst Daten in der App oder durch Löschen der App entfernen; iCloud-Daten verwaltest du unter iOS-Einstellungen › dein Name › iCloud."),
    ("Änderungen", "Ändert sich diese Erklärung, wird die neue Fassung auf dieser Seite mit aktuellem Datum veröffentlicht."),
    ("Verantwortlicher und Kontakt", "Silvano Cavallina, Entwickler von Catombera."),
  ]),
"fr": dict(
  nav=("Catombera", "Assistance", "Confidentialité"),
  tag="Vos finances personnelles, simples et privées.",
  home=[
    "Catombera est une app pour iPhone et Apple Watch pour garder en ordre comptes, dépenses, revenus, budgets et échéances.",
    "Photographiez un ticket et Catombera remplit seule le montant, la date et le commerçant. Tout se passe sur votre téléphone.",
    "Pas de publicité, pas de pistage. Vos données restent sur votre appareil et dans votre iCloud.",
  ],
  sup_t="Assistance",
  sup_intro="Une question ou un problème ? Écrivez-nous : nous répondons généralement en quelques jours.",
  contatto="E-mail",
  faq=[
    ("Où sont enregistrées mes données ?", "Sur votre iPhone et, si iCloud est activé, dans votre iCloud privé. Le développeur ne peut pas les voir."),
    ("Comment synchroniser mes appareils ?", "Connectez-vous avec le même compte Apple et activez iCloud pour Catombera dans les Réglages d'iOS."),
    ("Comment faire une sauvegarde ?", "Dans Réglages › Sauvegarde et restauration, vous pouvez créer une copie dans iCloud Drive et exporter les opérations en CSV."),
    ("Comment lire un ticket ?", "Dans une nouvelle opération, touchez Scanner ou Photothèque : Catombera lit le total, la date et le commerçant sur l'appareil."),
    ("Comment restaurer un achat Catombera Pro ?", "Ouvrez Catombera Pro et touchez Restaurer les achats, avec le même compte Apple que pour l'achat."),
    ("Comment résilier l'abonnement ?", "Réglages d'iOS › votre nom › Abonnements › Catombera Pro. L'abonnement est géré par Apple."),
  ],
  faq_t="Questions fréquentes",
  pri_t="Politique de confidentialité",
  agg="Dernière mise à jour",
  pri=[
    ("En bref", "Catombera ne collecte aucune donnée personnelle. Le développeur ne reçoit, ne voit et ne vend pas vos données. Pas de publicité, pas de statistiques d'usage, pas de pistage."),
    ("Où restent vos données", "Comptes, opérations, budgets, tickets et réglages sont enregistrés sur votre appareil. Si vous activez iCloud, ils sont synchronisés dans votre base iCloud privée et, si vous le choisissez, copiés dans votre dossier iCloud Drive. Ces services sont gérés par Apple selon sa politique de confidentialité ; le développeur n'y a pas accès."),
    ("Appareil photo et photos", "L'appareil photo et les photos que vous choisissez servent uniquement à lire les tickets. Le texte est lu sur l'appareil et l'image reste jointe à l'opération, dans vos données."),
    ("Face ID", "Le verrouillage par Face ID ou code utilise les fonctions de sécurité d'iOS. Catombera ne reçoit ni ne conserve de données biométriques."),
    ("Taux de change", "Si vous utilisez des devises étrangères, l'app télécharge les taux auprès de services publics (Frankfurter / Banque centrale européenne et currency-api). Seul le taux est demandé ; aucune de vos données n'est envoyée. Comme pour toute connexion internet, ces services peuvent voir l'adresse IP."),
    ("Logos des comptes", "Si vous saisissez l'adresse d'un site dans un compte et touchez « Utiliser le logo du site », l'app télécharge l'icône depuis ce site, et seulement à ce moment-là. Aucune de vos données n'est envoyée, ni au site ni au développeur ; comme pour toute connexion internet, le site peut voir l'adresse IP. Le logo reste dans vos données."),
    ("Achats", "Abonnements et achats sont gérés par Apple via l'App Store. Le développeur ne reçoit pas vos données de paiement."),
    ("Apple Watch, widgets, Siri et notifications", "Ils fonctionnent sur vos appareils : l'iPhone envoie les résumés à votre Apple Watch et aux widgets, et les rappels sont des notifications locales."),
    ("Enfants", "Catombera ne s'adresse pas spécifiquement aux enfants et ne collecte les données de personne."),
    ("Suppression des données", "Vous pouvez supprimer les données dans l'app ou en supprimant l'app ; les données iCloud se gèrent dans Réglages d'iOS › votre nom › iCloud."),
    ("Modifications", "Si cette politique change, la nouvelle version sera publiée sur cette page avec la date mise à jour."),
    ("Responsable et contact", "Silvano Cavallina, développeur de Catombera."),
  ]),
"es": dict(
  nav=("Catombera", "Soporte", "Privacidad"),
  tag="Tus finanzas personales, sencillas y privadas.",
  home=[
    "Catombera es una app para iPhone y Apple Watch para tener en orden cuentas, gastos, ingresos, presupuestos y vencimientos.",
    "Haz una foto a un tique y Catombera rellena sola el importe, la fecha y el comercio. Todo ocurre en tu teléfono.",
    "Sin publicidad ni rastreo. Tus datos se quedan en tu dispositivo y en tu iCloud.",
  ],
  sup_t="Soporte",
  sup_intro="¿Tienes una pregunta o un problema? Escríbenos: solemos responder en pocos días.",
  contatto="Correo",
  faq=[
    ("¿Dónde se guardan mis datos?", "En tu iPhone y, si iCloud está activado, en tu iCloud privado. El desarrollador no puede verlos."),
    ("¿Cómo sincronizo mis dispositivos?", "Inicia sesión con la misma cuenta de Apple y activa iCloud para Catombera en los Ajustes de iOS."),
    ("¿Cómo hago una copia de seguridad?", "En Ajustes › Copia y restauración puedes crear una copia en iCloud Drive y exportar los movimientos a CSV."),
    ("¿Cómo leo un tique?", "En un movimiento nuevo toca Escanear o Fototeca: Catombera lee el total, la fecha y el comercio en el dispositivo."),
    ("¿Cómo restauro una compra de Catombera Pro?", "Abre Catombera Pro y toca Restaurar compras, con la misma cuenta de Apple de la compra."),
    ("¿Cómo cancelo la suscripción?", "Ajustes de iOS › tu nombre › Suscripciones › Catombera Pro. La suscripción la gestiona Apple."),
  ],
  faq_t="Preguntas frecuentes",
  pri_t="Política de privacidad",
  agg="Última actualización",
  pri=[
    ("En resumen", "Catombera no recoge datos personales. El desarrollador no recibe, no ve y no vende tus datos. No hay publicidad, estadísticas de uso ni rastreo."),
    ("Dónde se quedan tus datos", "Cuentas, movimientos, presupuestos, tiques y ajustes se guardan en tu dispositivo. Si activas iCloud, se sincronizan en tu base de datos privada de iCloud y, si lo eliges, se copian en tu carpeta de iCloud Drive. Estos servicios los gestiona Apple según su política de privacidad; el desarrollador no tiene acceso."),
    ("Cámara y fotos", "La cámara y las fotos que eliges sirven solo para leer tiques. El texto se lee en el dispositivo y la imagen queda adjunta al movimiento, en tus datos."),
    ("Face ID", "El bloqueo con Face ID o código usa las funciones de seguridad de iOS. Catombera no recibe ni guarda datos biométricos."),
    ("Tipos de cambio", "Si usas divisas extranjeras, la app descarga los tipos de cambio de servicios públicos (Frankfurter / Banco Central Europeo y currency-api). Solo se pide el tipo; no se envía ningún dato tuyo. Como en toda conexión a internet, estos servicios pueden ver la dirección IP."),
    ("Logotipos de las cuentas", "Si escribes la dirección de un sitio en una cuenta y tocas \"Usar el logotipo del sitio\", la app descarga el icono de ese sitio, y solo en ese momento. No se envía ningún dato tuyo, ni al sitio ni al desarrollador; como en toda conexión a internet, el sitio puede ver la dirección IP. El logotipo queda en tus datos."),
    ("Compras", "Las suscripciones y compras las gestiona Apple a través del App Store. El desarrollador no recibe tus datos de pago."),
    ("Apple Watch, widgets, Siri y notificaciones", "Funcionan en tus dispositivos: el iPhone envía los resúmenes a tu Apple Watch y a los widgets, y los recordatorios son notificaciones locales."),
    ("Menores", "Catombera no está dirigida específicamente a menores y no recoge datos de nadie."),
    ("Eliminar los datos", "Puedes borrar los datos desde la app o eliminando la app; los datos de iCloud se gestionan en Ajustes de iOS › tu nombre › iCloud."),
    ("Cambios", "Si esta política cambia, la nueva versión se publicará en esta página con la fecha actualizada."),
    ("Responsable y contacto", "Silvano Cavallina, desarrollador de Catombera."),
  ]),
"pt-PT": dict(
  nav=("Catombera", "Suporte", "Privacidade"),
  tag="As suas finanças pessoais, simples e privadas.",
  home=[
    "O Catombera é uma app para iPhone e Apple Watch para manter em ordem contas, despesas, receitas, orçamentos e prazos.",
    "Fotografe um talão e o Catombera preenche sozinho o valor, a data e o comerciante. Tudo acontece no seu telemóvel.",
    "Sem publicidade nem rastreio. Os seus dados ficam no seu dispositivo e no seu iCloud.",
  ],
  sup_t="Suporte",
  sup_intro="Tem uma pergunta ou um problema? Escreva-nos: normalmente respondemos em poucos dias.",
  contatto="E-mail",
  faq=[
    ("Onde são guardados os meus dados?", "No seu iPhone e, se o iCloud estiver ativo, no seu iCloud privado. O programador não os consegue ver."),
    ("Como sincronizo os meus dispositivos?", "Inicie sessão com a mesma conta Apple e ative o iCloud para o Catombera nas Definições do iOS."),
    ("Como faço uma cópia de segurança?", "Em Definições › Cópia e restauro pode criar uma cópia no iCloud Drive e exportar os movimentos em CSV."),
    ("Como leio um talão?", "Num novo movimento toque em Digitalizar ou Fototeca: o Catombera lê o total, a data e o comerciante no dispositivo."),
    ("Como restauro uma compra do Catombera Pro?", "Abra o Catombera Pro e toque em Restaurar compras, com a mesma conta Apple usada na compra."),
    ("Como cancelo a assinatura?", "Definições do iOS › o seu nome › Assinaturas › Catombera Pro. A assinatura é gerida pela Apple."),
  ],
  faq_t="Perguntas frequentes",
  pri_t="Política de privacidade",
  agg="Última atualização",
  pri=[
    ("Em resumo", "O Catombera não recolhe dados pessoais. O programador não recebe, não vê e não vende os seus dados. Não há publicidade, estatísticas de utilização nem rastreio."),
    ("Onde ficam os seus dados", "Contas, movimentos, orçamentos, talões e definições são guardados no seu dispositivo. Se ativar o iCloud, são sincronizados na sua base de dados privada do iCloud e, se escolher, copiados para a sua pasta do iCloud Drive. Estes serviços são geridos pela Apple segundo a sua política de privacidade; o programador não tem acesso."),
    ("Câmara e fotografias", "A câmara e as fotografias que escolhe servem apenas para ler talões. O texto é lido no dispositivo e a imagem fica anexada ao movimento, nos seus dados."),
    ("Face ID", "O bloqueio com Face ID ou código usa as funções de segurança do iOS. O Catombera não recebe nem guarda dados biométricos."),
    ("Câmbios", "Se usar moedas estrangeiras, a app descarrega as taxas de câmbio de serviços públicos (Frankfurter / Banco Central Europeu e currency-api). Só é pedida a taxa; nenhum dado seu é enviado. Como em qualquer ligação à internet, estes serviços podem ver o endereço IP."),
    ("Logótipos das contas", "Se escrever o endereço de um site numa conta e tocar em \"Usar o logótipo do site\", a app descarrega o ícone desse site, e só nesse momento. Nenhum dado seu é enviado, nem ao site nem ao programador; como em qualquer ligação à internet, o site pode ver o endereço IP. O logótipo fica nos seus dados."),
    ("Compras", "As assinaturas e compras são geridas pela Apple através da App Store. O programador não recebe os seus dados de pagamento."),
    ("Apple Watch, widgets, Siri e notificações", "Funcionam nos seus dispositivos: o iPhone envia os resumos para o seu Apple Watch e para os widgets, e os lembretes são notificações locais."),
    ("Menores", "O Catombera não se destina especificamente a menores e não recolhe dados de ninguém."),
    ("Eliminar os dados", "Pode apagar os dados na app ou eliminando a app; os dados do iCloud gerem-se em Definições do iOS › o seu nome › iCloud."),
    ("Alterações", "Se esta política mudar, a nova versão será publicada nesta página com a data atualizada."),
    ("Responsável e contacto", "Silvano Cavallina, programador do Catombera."),
  ]),
"nl": dict(
  nav=("Catombera", "Support", "Privacy"),
  tag="Je persoonlijke financiën, eenvoudig en privé.",
  home=[
    "Catombera is een app voor iPhone en Apple Watch om rekeningen, uitgaven, inkomsten, budgetten en vervaldata bij te houden.",
    "Maak een foto van een bonnetje en Catombera vult zelf bedrag, datum en winkel in. Alles gebeurt op je telefoon.",
    "Geen advertenties, geen tracking. Je gegevens blijven op je apparaat en in je iCloud.",
  ],
  sup_t="Support",
  sup_intro="Heb je een vraag of een probleem? Schrijf ons: we antwoorden meestal binnen een paar dagen.",
  contatto="E-mail",
  faq=[
    ("Waar worden mijn gegevens bewaard?", "Op je iPhone en, als iCloud aan staat, in je privé-iCloud. De ontwikkelaar kan ze niet zien."),
    ("Hoe synchroniseer ik mijn apparaten?", "Log in met hetzelfde Apple Account en zet iCloud voor Catombera aan in de iOS-instellingen."),
    ("Hoe maak ik een reservekopie?", "In Instellingen › Reservekopie en herstel kun je een kopie in iCloud Drive maken en transacties als CSV exporteren."),
    ("Hoe lees ik een bonnetje in?", "Tik in een nieuwe transactie op Scan of Bibliotheek: Catombera leest totaal, datum en winkel op het apparaat."),
    ("Hoe herstel ik een aankoop van Catombera Pro?", "Open Catombera Pro en tik op Aankopen herstellen, met hetzelfde Apple Account als bij de aankoop."),
    ("Hoe zeg ik het abonnement op?", "iOS-instellingen › je naam › Abonnementen › Catombera Pro. Het abonnement wordt door Apple beheerd."),
  ],
  faq_t="Veelgestelde vragen",
  pri_t="Privacybeleid",
  agg="Laatst bijgewerkt",
  pri=[
    ("In het kort", "Catombera verzamelt geen persoonsgegevens. De ontwikkelaar ontvangt, ziet en verkoopt je gegevens niet. Er zijn geen advertenties, geen gebruiksstatistieken en geen tracking."),
    ("Waar je gegevens blijven", "Rekeningen, transacties, budgetten, bonnetjes en instellingen worden op je apparaat bewaard. Als je iCloud aanzet, worden ze gesynchroniseerd met je privé-iCloud-database en, als je dat kiest, gekopieerd naar je iCloud Drive-map. Deze diensten worden door Apple beheerd volgens het privacybeleid van Apple; de ontwikkelaar heeft geen toegang."),
    ("Camera en foto's", "De camera en de foto's die je kiest worden alleen gebruikt om bonnetjes te lezen. De tekst wordt op het apparaat gelezen en de afbeelding blijft bij de transactie, in je gegevens."),
    ("Face ID", "De vergrendeling met Face ID of code gebruikt de beveiligingsfuncties van iOS. Catombera ontvangt en bewaart geen biometrische gegevens."),
    ("Wisselkoersen", "Als je vreemde valuta gebruikt, haalt de app wisselkoersen op bij openbare diensten (Frankfurter / Europese Centrale Bank en currency-api). Alleen de koers wordt opgevraagd; er worden geen gegevens van jou verstuurd. Zoals bij elke internetverbinding kunnen deze diensten het IP-adres zien."),
    ("Logo's van rekeningen", "Als je bij een rekening een websiteadres invult en op \"Logo van de website gebruiken\" tikt, haalt de app het pictogram op van die website, en alleen op dat moment. Er worden geen gegevens van jou verstuurd, niet naar de website en niet naar de ontwikkelaar; zoals bij elke internetverbinding kan de website het IP-adres zien. Het logo blijft in jouw gegevens."),
    ("Aankopen", "Abonnementen en aankopen worden door Apple via de App Store afgehandeld. De ontwikkelaar ontvangt geen betaalgegevens."),
    ("Apple Watch, widgets, Siri en meldingen", "Ze werken op je apparaten: de iPhone stuurt overzichten naar je Apple Watch en de widgets, en herinneringen zijn lokale meldingen."),
    ("Kinderen", "Catombera is niet specifiek op kinderen gericht en verzamelt van niemand gegevens."),
    ("Gegevens verwijderen", "Je kunt gegevens in de app verwijderen of door de app te verwijderen; iCloud-gegevens beheer je in iOS-instellingen › je naam › iCloud."),
    ("Wijzigingen", "Als dit beleid verandert, wordt de nieuwe versie op deze pagina gepubliceerd met een bijgewerkte datum."),
    ("Verantwoordelijke en contact", "Silvano Cavallina, ontwikkelaar van Catombera."),
  ]),
}

CSS = """
:root{--verde:#1A9B59;--oro:#F6B92B;--testo:#1d2a22;--tenue:#5d6b63;--sfondo:#f6f8f6}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--testo);background:var(--sfondo);line-height:1.55}
header{background:var(--verde);color:#fff}
.barra{max-width:820px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;font-weight:700;font-size:20px;color:#fff;text-decoration:none}
.moneta{width:14px;height:14px;border-radius:50%;background:var(--oro);display:inline-block}
nav a{color:#fff;text-decoration:none;margin-right:14px;opacity:.92}nav a:hover{opacity:1;text-decoration:underline}
select{margin-left:auto;border-radius:8px;border:0;padding:5px 8px;font:inherit}
main{max-width:820px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:30px;margin:.2em 0 .4em}h2{font-size:19px;margin:1.6em 0 .3em;color:var(--verde)}
.tag{font-size:19px;color:var(--tenue)}
.scheda{background:#fff;border-radius:16px;padding:18px 22px;box-shadow:0 1px 3px rgba(0,0,0,.06);margin:18px 0}
.data{color:var(--tenue);font-size:14px}
a{color:var(--verde)}
footer{max-width:820px;margin:0 auto;padding:0 20px 40px;color:var(--tenue);font-size:14px}
[data-lang]{display:none}
html:not(.js) [data-lang="it"],html:not(.js) [data-lang="en"]{display:block}
"""

JS = """
<script>
document.documentElement.classList.add('js');
(function(){
  var L=%s, q=new URLSearchParams(location.search).get('lang');
  var pick=function(c){c=(c||'').toLowerCase();if(c.indexOf('pt')==0)return 'pt-PT';c=c.slice(0,2);return L.indexOf(c)>=0?c:null};
  var l=pick(q)||pick(localStorage.getItem('lingua'))||pick(navigator.language)||'en';
  function mostra(l){document.querySelectorAll('[data-lang]').forEach(function(e){e.style.display=e.getAttribute('data-lang')==l?'block':'none'});
    document.documentElement.lang=l;var s=document.getElementById('lingua');if(s)s.value=l;
    document.querySelectorAll('nav a').forEach(function(a){a.href=a.getAttribute('data-href')+'?lang='+l});}
  document.addEventListener('DOMContentLoaded',function(){mostra(l);document.getElementById('lingua').addEventListener('change',function(e){l=e.target.value;localStorage.setItem('lingua',l);mostra(l)})});
})();
</script>
""" % repr(LINGUE).replace("'", '"')

def esc(s): return html.escape(s, quote=False)

def pagina(prof, titolo, corpo):
    base = "../" * (prof - 1) or "./"
    opts = "".join(f'<option value="{l}">{NOMI[l]}</option>' for l in LINGUE)
    navs = []
    for l in LINGUE:
        n = T[l]["nav"]
        navs.append(f'<span data-lang="{l}" style="display:none"></span>')
    nav = (f'<nav><a data-href="{base}" href="{base}">{esc(T["it"]["nav"][0])}</a>'
           f'<a data-href="{base}support/" href="{base}support/" class="n1">Support</a>'
           f'<a data-href="{base}privacy/" href="{base}privacy/" class="n2">Privacy</a></nav>')
    return f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titolo)}</title><meta name="description" content="Catombera – app per le finanze personali per iPhone e Apple Watch.">
<style>{CSS}</style>{JS}</head><body>
<header><div class="barra"><a class="logo" href="{base}"><span class="moneta"></span>Catombera</a>{nav}
<select id="lingua" aria-label="Language">{opts}</select></div></header>
<main>{corpo}</main>
<footer>© 2026 Silvano Cavallina</footer>
</body></html>
"""

def home():
    out = []
    for l in LINGUE:
        t = T[l]
        ps = "".join(f"<p>{esc(p)}</p>" for p in t["home"])
        out.append(f'<section data-lang="{l}" lang="{l}"><h1>Catombera</h1><p class="tag">{esc(t["tag"])}</p>'
                   f'<div class="scheda">{ps}</div>'
                   f'<p><a href="support/?lang={l}">{esc(t["nav"][1])}</a> · <a href="privacy/?lang={l}">{esc(t["nav"][2])}</a></p></section>')
    return "".join(out)

def supporto():
    out = []
    for l in LINGUE:
        t = T[l]
        faq = "".join(f"<h2>{esc(q)}</h2><p>{esc(a)}</p>" for q, a in t["faq"])
        out.append(f'<section data-lang="{l}" lang="{l}"><h1>{esc(t["sup_t"])}</h1><p>{esc(t["sup_intro"])}</p>'
                   f'<div class="scheda">{contatto_html(l, t)}</div>'
                   f'<h1 style="font-size:24px;margin-top:1.4em">{esc(t["faq_t"])}</h1>{faq}</section>')
    return "".join(out)

def privacy():
    out = []
    for l in LINGUE:
        t = T[l]
        corpo = "".join(f"<h2>{esc(h)}</h2><p>{esc(p)}</p>" for h, p in t["pri"])
        out.append(f'<section data-lang="{l}" lang="{l}"><h1>{esc(t["pri_t"])}</h1>'
                   f'<p class="data">{esc(t["agg"])}: {DATA[l]}</p>{corpo}'
                   f'<p>{contatto_html(l, t)}</p></section>')
    return "".join(out)

qui = os.path.dirname(os.path.abspath(__file__))
def scrivi(rel, testo):
    p = os.path.join(qui, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(testo)

scrivi("catombera/index.html", pagina(1, "Catombera", home()))
scrivi("catombera/support/index.html", pagina(2, "Catombera – Support", supporto()))
scrivi("catombera/privacy/index.html", pagina(2, "Catombera – Privacy", privacy()))
scrivi("index.html", '<!DOCTYPE html><html><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=catombera/"><title>Catombera</title></head><body><a href="catombera/">Catombera</a></body></html>\n')
scrivi(".nojekyll", "")
print("ok")

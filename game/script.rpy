default sanity = 0 # Счетчик рассудка - будет изменяться по мере игры. Влияет на некоторые решения и выборы в дальнейшем

init python:
    renpy.music.register_channel("silence", mixer="sfx")

# Определение персонажей игры.
define sasha = Character('Саша:', kind=nvl, who_color="#008000", what_color="#f0f8ff", who_size=30, what_size=22, what_xpos=230)
define msg = Character("Сострадальцы:", kind=nvl, who_color="#ff6347", what_color="#f0f8ff", who_size=30, what_size=22)
define nar = Character(None, kind=nvl, what_size=24, what_xpos=120)
define s = Character('Саша')
define phrases = [
    "ВОЗДУХА!",
    "НЕ МОГУ ДЫШАТЬ!",
    "ОТПУСТИ!",
    "БОЛЬНО!",
    "НЕ СДАВАТЬСЯ!",
    "СОБЕРИСЬ!",
    "ВЗДОХНУТЬ!",
    "УБЕРИ РУКИ!",
    "БОРИСЬ!",
    "РАЗОЖМИ ПАЛЬЦЫ ГНИДА!"
]

image Sasha_hmm = Transform("images/sprites/sasha/sasha_hmm.png", zoom=0.47)
image Sasha_norm = Transform("images/sprites/sasha/sasha_norm.png", zoom = 0.47)
image Sasha_angry = Transform("images/sprites/sasha/sasha_angry.png", zoom = 0.47)
image Sasha_terror = Transform("images/sprites/sasha/sasha_terror.png", zoom = 0.47, yoffset=15)
image outside_bus = Transform("images/backgrounds/bus_outside.png", xysize=(1920, 1080))
image colledge = Transform("images/backgrounds/college/exterior.png", xysize=(1920, 1080))
image holl = Transform("images/backgrounds/college/first_floor/holl.png", xysize=(1920, 1080))
image academic_department = Transform("images/backgrounds/college/first_floor/academic_department.png", xysize=(1920, 1080))
image dark_holl = Transform("images/backgrounds/college/first_floor/dark_holl.png", xysize=(1920, 1080))
image dark_Sasha_hmm = Transform("images/sprites/sasha/sasha_hmm_dark.png", zoom = 0.47)
image dark_terror_scared = Transform("images/sprites/sasha/sasha_terror_dark.png", zoom = 0.47, yoffset=15)
image academic_department_open = Transform("images/backgrounds/college/first_floor/academic_department_open.png", xysize=(1920, 1080))
image sasha_scared = Transform("images/sprites/sasha/sasha_scared.png", zoom=0.47)
image botat = Transform("images/sprites/enemies/sereja_botat.png", zoom=0.27, yoffset=1.0)
image enter = Transform("images/backgrounds/college/first_floor/enter.png", xysize=(1920, 1080))
image comutator = Transform("images/sprites/enemies/komutator_man.png", zoom=0.47)
image gasp = Transform("images/illustrations/scene_of_gasp.png", zoom=0.48)
image corridor = Transform("images/backgrounds/college/first_floor/corridor.png", xysize=(1920, 1080))

transform lamp_blink: # Свет
    linear 0.04 matrixcolor BrightnessMatrix(-0.75)
    linear 0.04 matrixcolor BrightnessMatrix(0.0)

transform blink_text:
    alpha 1.0
    linear 0.6 alpha 0.2
    linear 0.6 alpha 1.0
    repeat

transform shake:
    yalign 1.0
    xoffset 0 yoffset 0
    linear 0.04 xoffset -12 yoffset 3
    linear 0.04 xoffset 12 yoffset -3
    linear 0.04 xoffset -8 yoffset 2
    linear 0.04 xoffset 8 yoffset -2
    linear 0.04 xoffset 0 yoffset 0

transform pulse:
    xoffset 0 yoffset 0
    linear 0.05 xoffset -1 yoffset 1
    linear 0.05 xoffset 1 yoffset -1
    linear 0.05 xoffset 0 yoffset 0
    repeat


label splashscreen:
    call screen content_warning
    return


label start:
    jump chapter_1

label chapter_1:
    call chapter_intro(1) from chapter_1_intro_done
    play music "<volume 0.5>sounds/music/Cruising.mp3" fadein 1.5 fadeout 1.5

    "Автобус мирно качается.{w=0.3} Внутри люди набиты как шпроты в банке."

    window hide
    scene outside_bus with fade
    pause 1.0
    window show Dissolve(0.6)

    "Духота,{w=0.2} и сквозь галдеж живых существ не слышно музыки в наушниках. {w=0.2}Поэтому Александр ненавидит кататься в автобусах."
    "Он мог бы выразить ещё множество лестных комментариев в адрес его попутчиков, но такое увы не принято выражать в публичных текстах. {w=0.2}По крайней мере, его радует мысль, что ещё немного — и скоро он сможет забыть о таких поездках."
    "Александр отчислился.{w=0.2} «СА», или «Сетевое и системное администрирование», было не для него. {w=0.2}Сложная программа, да и, в общем, ему не нравился процесс обучения. {w=0.2}Так что вопрос об отчислении — по собственному желанию — был вопросом времени. И вот остался последний этап — забрать документы."

    window hide
    scene black with Dissolve(1.0)
    window show Dissolve(0.6)

    "Автобус останавливается на нужной остановке. {w=0.2}Сквозь тесное сплетение тел Саша выходит на улицу и вдыхает полной грудью. {w=0.2}Пора закончить неудавшуюся арку."

    window hide
    scene colledge with Dissolve(0.6)
    window show Dissolve(0.6)

    "Колледж всё такое же скучное место. {w=0.2}Что-то есть в нём такое ползучее и противное. {w=0.2}Будто из самой вонючей прелой банки достают самого огромного жирного червяка и садят тебе на спину. {w=0.6}{cps=100}{i}Гадость! {/i}{/cps}{w=0.2}Ещё и этот свет блеклый, {w=0.2}будто в морге. "
    "Саша в предпоследний раз использует чип, проходит через турникет и быстрым шагом спускается в гардеробную, попутно снимая свою куртку."
    "В гардеробной пусто. {w=0.2}Никого, от слова совсем, даже гардеробщицы нет. {w=0.2}По сути, его же вины нет, что никого ответственного на своём месте нет. {w=0.2}Тогда он просто пройдёт в одну из них и повесит куртку."
    "Учебная часть находится справа от входа, но перед этим стоит проверить, не пришло ли что-то от ребят."
    "В «СА» Саша успел обзавестись несколькими друзьями. {w=0.2}Активное общение пришло как-то само. {w=0.2}Учитывая ещё, что группа быстро перешла из среднего размера в теорию о {w=0.1}{i}«закрытии из-за малого количества»{/i}."
    "Учитывая это, можно сказать, «СА» само попросило его провести с ним последний день. {w=0.2}В последний раз Саша почувствует себя частью этого странного коллектива."
    "Открыв мессенджер, Саша увидел новое сообщений в общем чате."

    nvl show Dissolve(0.6)

    msg "«В двенадцать у учебной части обед» {w=0.2}{i}Прочитано в 10:34{/i}"
    msg "«Мы на четвертом в 405, ты где?»"

    nvl hide

    scene black with Dissolve(0.6)
    window show

    "И в этот момент Саша толкает входную дверь на первый этаж."

    window hide
    scene holl with Dissolve(0.6)
    pause 1.3
    window show

    "Его встречает холл — самое шумное место в колледже. {w=0.2}Посередине холла — столб, а напротив входа — зеркало, от картины до картины."
    "Слева и справа — подиумы, поднятые на уровень трех ступенек. {w=0.2}Пройти направо — будет коридор, ведущий в студию «Монитор» и остальные кабинеты, а также в коридор учебной части."
    "Налево — сначала дверь в столовую, а далее учебные кабинеты. {w=0.2}Конечно, так же с обоих сторон есть лестницы на следующие этажи."

    show Sasha_hmm with Dissolve(0.6)

    s "{i}Время 11:47. Странно.{/i}"
    "Большая перемена в самом разгаре, а на первом этаже никого. {w=0.2}Обычно стоит галдёж на весь этаж, активно движется куча голодных студентов: кто в столовую, кто на улицу; {w=0.2}на подиумах заняты все места, и у зеркала прихорашиваются хотя бы пара ребят."

    hide Sasha_hmm
    show Sasha_norm

    "Но сейчас здесь никого, что невольно вызывает мурашки по спине. {w=0.2}Глухая тишина, что разбивается о звуки ходьбы Саши, и неловкое ощущение отстраненности. {w=0.2}Будто ему тут не место, он уже стал лишним в этом помещении. "
    "Неважно, скоро это закончится, сейчас важнее успеть в учебную часть."
    "Идя по коридору, блеклый свет ламп всё сильнее раздражал глаза. {w=0.2}Оставшийся прелый запах от смешивания духоты потных тел и чьих-то ядрено-сладких духов забивал нос и заставлял глубже дышать. {w=0.2}Чем дольше Саша оставался в этом месте, тем хуже ему становилось."

    scene academic_department with Dissolve(0.6)

    "Наконец, дойдя до кабинета учебной части, он дёрнул ручку — дверь не открылась. {nw}"

    play sound "sounds/door01.mp3"
    extend "{w=0.2}Ещё раз — тот же результат."
    scene academic_department_open
    play sound "sounds/door02.mp3"
    extend " С третьего раза получилось, и она со скрипом открылась."
    show Sasha_norm at left with Dissolve(0.6)

    s "Извините?"
    "Но в учебной части никого не было. {w=0.2}Саша стоял на пороге пустого кабинета. {w=0.2}Столы стояли на месте, стулья так же, только задвинутые за столы; {w=0.2}бумаги лежали ровными стопками. {w=0.2}Задернутые жалюзи создавали странную сонную атмосферу. {w=0.2}Казалось, в колледж сегодня никто не приходил"
    "Только сейчас до Саши дошло, что и охраны он не видел. {w=0.2}Хотя будто он особо не заглядывался, кто есть на входе. {w=0.2}По обыкновению быстро прошёл мимо и поспешил куда ему надо. "
    "Охранники не начинали смену, учебная часть не явилась в бюрократический Ад, студенты нагло прогуливали уроки."

    hide Sasha_norm
    show Sasha_angry at left
    "Всё это время Саша оставался в ступоре на пороге. Он решил открыть телефон и проверить: может, он не так прочитал? Или он из-за ожидания самых длинных каникул приехал в воскресенье?"
    
    nvl clear
    nvl show Dissolve(0.6)
    msg "{cps=400} «В двенадцать у учебной части обед» {i}Прочитано в 10:34{/i}{/cps}{nw}"
    msg "{cps=400} «Мы на четвертом в 405, ты где?» {i}Прочитано в 11:47{/i}{/cps}"

    nvl hide dissolve

    "На часах 11:50. {w=0.2}Он не перепутал дни. {w=0.2}Да и колледж был бы закрыт в воскресенье..."
    "Он выходит из кабинета, набирая сообщение."
    "{cps=50}«В учебной части никого нет. {w=0.2}Пойду к вам, после обеда вернусь».{/cps}"
    "{i}Отправить.{/i}"
    
    scene holl with Dissolve(0.3)
    show Sasha_norm at right with Dissolve(0.3)

    "Дабы дойти до 405, лучше всего пройти по левой, от входа, лестнице."
    "В коридоре стоял всё тот же отвратительный запах, но он стал сильнее. {w=0.2}Сжимал горло до тошнотворного удушения, из-за чего глаза начинали слезиться. {w=0.2}Мир стал мыльнее, глухая тишина сохранялась, а желание наконец-то сбежать из этого ада усиливалось с каждым шагом. {w=0.2}"
    
    hide Sasha_norm
    show Sasha_hmm at right
    show Sasha_hmm:
        xalign 1.0
        ease 2.5 xalign 0.0
    $ renpy.pause(0.7, hard=True) # Хард-пауза для нормального отображения анимаций

    "Может, написать ребятам и свалить?"
    s "{i}Да не, я же пообещал, что приду{/i}"

    play sound "sounds/lamp_sound.mp3"

    "Лампы стали странно гудеть, будто активно нагревались, накалялись..."
    
    stop sound fadeout 1.5

    "Первый раз мигнуло...{w=0.6}{nw}"
    play sound "sounds/lamp_off.mp3"
    show holl at lamp_blink
    show Sasha_hmm at lamp_blink

    "Второй...{w=0.6}{nw}"
    play sound "sounds/lamp_off.mp3"
    show holl at lamp_blink
    show Sasha_hmm at lamp_blink

    "Третий...{w=0.7}{nw}"
    play sound "sounds/lamp_off.mp3"
    show holl at lamp_blink
    show Sasha_hmm at lamp_blink

    play sound "sounds/lights_off.mp3"
    "{w=0.8}{nw}"
    scene dark_holl
    show dark_Sasha_hmm at left
    stop music fadeout 1.5
    "И Все потухло."
    hide dark_Sasha_hmm
    show dark_terror_scared at left, shake
    play music "<volume 7.0>sounds/heartbeat.mp3" fadein 1.5 fadeout 1.5

    "От страха Саша прижался к зеркалу. {w=0.2}Стало настолько темно, что не было видно даже очертаний рук; {w=0.2}к тому же запах никуда не пропал. {w=0.2}Почему сюда не попадает дневной свет из окон?"
    
    play sound "sounds/lamp_off.mp3"
    scene holl
    show Sasha_terror at left
    stop music fadeout 1.5

    "В следующий момент включился свет, звуки человеческой деятельности и пропал запах. {w=0.2}Саша посмотрел на окна и за стеклом выросла стена. {w=0.2}Или картинка настолько сильно размылась?"
    
    play music "sounds/breathe.mp3"
    hide Sasha_terror
    show sasha_scared at left

    "Саша попробовал зажмуриться и ещё раз посмотреть. {w=0.2}Протер глаза рукавом, зажмурился и широко раскрыв глаза, ещё раз посмотрел. {w=0.2}Ничего не изменилось, стена продлилась на улицу и буквально замуровала окна."
    
    play music "sounds/music/Uneasiness.mp3" fadein 2.0 fadeout 0.5
    play sound "<volume 3.0>sounds/rolling_in_cab.mp3"

    "Вдруг кто-то стал громко кататься на офисном стуле. {w=0.2}Колесики громко бились об неровности кафеля, создавая ритмичный стук. {w=0.2}Это привело Сашу в чувства и решив, что это не его проблемы, поспешил к лестнице. {w=0.2}Хотя бы жизнь в эти стены вернулась."
    
    hide sasha_scared
    show Sasha_hmm at left

    "Да и тем более, может он не так все понял?"

    "Не успев даже приблизится к заветной лестнице, кто-то выкатился из кабинета. {w=0.2}Звук застыл. {w=0.2}Саша пригляделся в даль коридора, было любопытно кто такой смелый, что бы вытаскивать стулья из 103. {w=0.2}Поразительно как Сергей Иванович ещё не убил студента."
    "Лучше бы он не видел. {w=0.2}Лучше бы забил и пошел дальше подниматься."
    "Это был не кто-то. {w=0.2}Это было что-то. {w=0.2}Даже из далека, Саша понял, что от этого не стоит ждать чего-то хорошего."
    
    hide Sasha_hmm
    show Sasha_terror at left

    s "Это что за картофелина?"
    scene corridor
    show botat:
        zoom 0.18
        anchor(0.5, 1.0)
        pos(0.49, 0.54)
    
    play sound "<volume 3.0>sounds/rolling_in_cab.mp3" loop
    "На том самом зелёном офисном стуле из 103 кабинета восседало оно. {w=0.2}Масса похожая формой на геоид, который постоянно плывет своими неровностями, а из его ямок торчат камеры, а из них еще, и так до того, пока не сольются."
    "Оно продолжало стукаться колесиками по неровностям кафеля, двигало камерами, искало и издавала еле слышимый звуки, будто что-то копается в живом."
    stop sound fadeout 1.5
    "Существо нашло и направило все камеры на единственного человека в этом коридоре."
    
    scene holl
    show Sasha_terror at left
    with Dissolve(0.6)

    "Нечто стало приближаться, громко разнесся звук удара колесиков об кафель."
    stop sound fadeout 1.5
    "Ни секунды раздумывая, Саша побежал в противоположную сторону. {w=0.2}Штука становилась все ближе. {w=0.2}Колесики стучали ближе и ближе."
    
    window hide
    call screen timed_choice([
        ("Обогнуть столб.", "around"),
        ("Дальше по прямой", "straight")
    ], time_limit=4.0, timeout_value="straight")
    window show
    
    if _return == "straight":
        $ sanity -= 1

        show Sasha_terror:
            xalign 0.0
            ease 1.5 xalign 1.0
        $ renpy.pause(1.5, hard=True)

        "Долго Саша не пробежал, в секунду он почувствовал как что-то теплое и скользкое схватило его за ногу и уронило об пол. {w=0.2}Сильно ударившись лбом об пол, Саша почувствовал как «это» наезжает колесом на ногу и..."
        play sound "<volume 3.0>sounds/123.mp3"
        "{w=0.7}{nw}"
        show botat:
            yalign 1.0
            xpos 0.0 xanchor 1.0
            linear 0.2 xalign 1.0
        stop sound fadeout 1.0
        $ renpy.pause(0.2, hard=True)
        scene black
        $ renpy.pause(2.0, hard=True)
        scene academic_department with Dissolve(0.6)
        show sasha_scared at left with Dissolve(0.6)

        "Саша приходит в себя уже в коридоре учебной части. {w=0.2}Ноги ноют, а голова ощущается такой пусто и невесомой. {w=0.2}Протерев глаза, Саша оглядывается и пытается вспомнить что только что было. {w=0.2}Мелькает колющая боль в руке, а после жгучая в висках"

    elif _return == "around":
        show Sasha_terror:
            xalign 0.0
            ease 1.0 xalign 0.5
        $ renpy.pause(1.0, hard=True)

        "Схватившись за столб, Саша проворачивает в поворот на манер тех стриптизерш из тик-тока, а после сразу прижимается к столбу спиной."

        play sound "<volume 3.0>sounds/123.mp3"
        pause 0.2
        show botat behind Sasha_terror:
            yalign 1.0
            xanchor 0.5 xpos -0.3
            linear 0.5  xalign 2.0
        stop sound fadeout 1.0
        $ renpy.pause(0.5, hard=True)
        play sound "sounds/glass break.mp3" volume 0.8
        "«Это» пролетает мимо. {w=0.2}Он громко дышит, пытаясь успокоится. {w=0.2}В конце коридора разбиваются стекла кабинета студии «Монитор» и «это» затихает."
    stop music fadeout 1.5
    
    "Саша выглядывает в коридор и видит лишь разбитые стекла. Он ждет ещё минуту на случай, если штука вновь выскочит. Но она не приходит. {w=0.2}Сейчас к нему наиболее безопасное и близкое место – кабинет учебной части, так что он туда и направляется."
    
    play silence "<volume 2.0>sounds/lamps_bzz.mp3" loop fadein 1.5
    if _return == "around":
        scene academic_department_open with Dissolve(0.6)
        show sasha_scared:
            xpos -0.2 xanchor 0.5 yalign 1.0
            ease 2.0 xalign 0.0
        $ renpy.pause(2.0, hard=True)

    "Все так же никого, но теперь тишина разбавляется гудением ламп. И ещё кое-что. Окон нет. Разве так было? Саша помнит жалюзи, они точно тут были. Они и навевали здесь сонную атмосферу, будто день и вовсе не начинался. Предварительно закрыв дверь на замок, Саша открывает телефон и смотрит сначала время."
    
    nvl clear
    nvl show Dissolve(0.5)
    nar "11:52. Одно не прочитанное сообщение."
    msg "«Ты где?» отправлено в 11:51."
    nar "Ровно в тот момент, как Саша заблокировал телефон и наткнулся на «это»."
    if _return == "straight":
        sasha "Это амба, тут нечто похожее на картошку катиться по коридорам, кажется, оно меня сбило"
    else:
        sasha "Это амба, тут нечто похожее на картошку катиться по коридорам, оно чуть не сбило меня"
    hide nvl dissolve

    "Сообщение не доходит. {w=0.2}Саша проверяет подключение и его нет. {w=0.2}Как и мобильного интернета."
    "«Спасибо, некий мистер» мелькает в мыслях и сразу в голове всплывает другая идея."
    
    play sound "sounds/sfx_call.mp3" loop fadeout 1.5
    "Он набирает в 112, по факту это же покушение на его жизнь! {w=0.2}Раз гудок. {w=0.2}Второй. {w=0.2}Поднимают трубку."

    stop sound
    play music "sounds/call.mp3" fadein 1.0 fadeout 1.5
    
    "И он слышит нечто схожее на завывание из ада, сирену, сообщения с того света и попытки подключения астрального скайпа. {w=0.2}Неописуемая ересь. {w=0.2}Кажется, в моменте Саша даже уверовал в Бога, хотя больше вопрос какого черта это звучит при звонке в 112?!"
   
    stop music fadeout 1.5

    play silence "sounds/lamps_bzz.mp3" loop fadein 1.0
    "Скинув трубку, он решил, что пошло-ка оно все и пусть эти ереси сами к нему приходят. {w=0.2}Посидит в теплом, уютном Ростиксе и поест. {w=0.2}Да, такой стресс стоит вкусно заесть."
    "Вновь выглянув в коридор, Сашу встречает лишь такой же гул ламп, сырость коридора и сумрачный, на грани темноты, кабинет студии «Монитор». {w=0.2}В остальном это мертвая тишина."
    
    scene holl with dissolve

    play sound "sounds/glass.mp3"
    "Немного прождав, Саша проходит к выходу на цоколь и слышит как падает кусочек стекла на пол и шумно разбивается. {nw}"
    play sound "sounds/running.mp3"
    extend "{w=0.2}Сердце уходит в пятки и он срывается на бег прямо на лестнице."

    scene enter with dissolve
    $ renpy.pause(0.7, hard=True)
    stop sound
    stop silence fadeout 1.0

    "Гардероб, куртка и плевать на номерок, дверь на выход."
    "Саша врезается в неё, пытается дернуть на себя, пока его кто-то не хватает за плечи своими огромными ладонями, сжимая словно тиски. {w=0.2}Боль пронизывает плечи и Саша шипит, резко поворачивая голову и видит другое нечто."
    
    play music "<from 256 to 330>sounds/music/Harbinger.mp3" fadein 1.0 fadeout 1.0
    show comutator with Dissolve(0.6)
    $ renpy.force_autosave(take_screenshot=True, block=True)
    "Тело человеческое, так ещё и накаченное, но голова коммутатор, Саша даже успевает рассмотреть что это чертово cisco!"
    
    play sound "<volume 1.5>sounds/punch.mp3"
    play music "<from 339 to 358>sounds/music/Harbinger.mp3"
    scene black
    show gasp at pulse, center

    "Горло прошибает боль, большие ладони обвивают шею Саши и сжимают, перекрывая проход воздуху. {w=0.2}Рот рефлекторно пытается всосать воздух. {w=0.2}Ногти впиваются в запястья гибрида и раздирает кожу. {w=0.2}Существо стало громче гудеть."
    "И сильнее сжало ладони..."

    window hide

    call screen minigame(
        time_limit={"easy" : 12.0, "hard" : 8.0}.get(persistent.game_difficulty, 10.0),
        phrases=phrases,
        difficulty={"easy": 0.009, "hard": 0.016}.get(persistent.game_difficulty, 0.012)
    ) with dissolve

    scene black
    window show
    
    if _return == "lose":
        $ renpy.pause(1.0, hard=True)
        stop music fadeout 2.0
        scene black
        "В ладонях существа хрустит шея. {w=0.2}В глазах все темнеет. {w=0.2}Тело со шлепком падает на пол и не встает."
    else:
        scene black
        $ renpy.pause(1.0, hard=True)
        stop music fadeout 2.0

        "Повоевав с гибридом и выпутавшись из его рук Саша прыжками по ступенькам возвращается на первый этаж. {w=0.2}Чуть ли не падая поворачивает налево, хватается за угол стены и запрыгивает на следующие ступени. {w=0.2}Ему нужно на четвертый этаж, к ребятам, в безопасность, узнать что тут происходит."
        
        scene holl with dissolve
        play music "<from 22>sounds/music/Impure Spectrum.mp3" fadein 1.0 fadeout 2.0 volume 0.5

        "Вдали слышится как хрустит стекло и бьются колесики об кафель. {w=0.2}А на лестничном пролете, слышно как Саша скрипит подошвой кроссовок, перепрыгивая ступень за ступенью, поднимаясь выше и выше..."
        
        jump chapter_2

label chapter_2:
    call chapter_intro(2) from chapter_2_intro_done



    $ renpy.end_replay()
    return

default sanity = 0 # Счетчик рассудка - будет изменяться по мере игры. Влияет на некоторые решения и выборы в дальнейшем

default wait_for_call = False
define config.say_allow_dismiss = lambda: not wait_for_call or not renpy.music.is_playing(channel="sound") # Условия для звонков (чтобы нельзя было пропускать до полного их прослушивания)

init python:
    renpy.music.register_channel("silence", mixer="sfx")

# Определение персонажей игры.
define sasha = Character('Саша:', kind=nvl, who_color="#008000", what_color="#f0f8ff", who_size=30, what_size=22, what_xpos=230)
define msg = Character("Сострадальцы:", kind=nvl, who_color="#ff6347", what_color="#f0f8ff", who_size=30, what_size=22)
define nar = Character(None, kind=nvl, what_size=24, what_xpos=120)
define s = Character('Саша', color="#008000")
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
image left_corridor_4 = Transform("images/backgrounds/college/fourth_floor/corridor_left.png", xysize=(1920, 1080))
image right_corridor_4 = Transform("images/backgrounds/college/fourth_floor/corridor_right.png", xysize=(1920, 1080))
image double_door = Transform("images/backgrounds/college/fourth_floor/double_door_front.png", xysize=(1920, 1080))
image left_corridor_4_close = Transform("images/backgrounds/college/fourth_floor/corridor_left_closed.png", xysize=(1920, 1080))
image 405_cab = Transform("images/backgrounds/college/fourth_floor/classroom_405.png", xysize=(1920, 1080))
image Sasha_tired = Transform("images/sprites/sasha/sasha_tired.png", zoom = 0.47)
image 408_dark = Transform("images/backgrounds/college/fourth_floor/408_cab.png", xysize=(1920, 1080))
image 408_cab = Transform("images/backgrounds/college/fourth_floor/408_light.png", xysize=(1920, 1080))
image right_corridor_4_dark = Transform("images/backgrounds/college/fourth_floor/right_dark_4.png", xysize=(1920, 1080))
image bloody_corridor = Transform("images/backgrounds/college/fourth_floor/right_dark_4_body.png", xysize=(1920, 1080))
image blood = Transform("images/backgrounds/college/fourth_floor/right_dark_4_trail.png", xysize=(1920, 1080))
image exit4 = Transform("images/backgrounds/college/fourth_floor/double_door_dark_open.png", xysize=(1920, 1080))

label hold_narration:
    window hide None
    show screen say(who=None, what=_last_say_what.removesuffix("{nw}"), _widget_properties={"what": {"style": "say_thought", "slow": False}})
    return

label resume_narration:
    hide screen say
    window auto show None
    return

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

transform mini_shake:
    yalign 1.0
    xoffset 0 yoffset 0
    linear 0.04 xoffset -20 yoffset 0
    linear 0.04 xoffset 20 yoffset 0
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
    $ activate_chapter_run(new_game=True)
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
        $ renpy.end_replay()
        return
    else:
        scene black
        $ renpy.pause(1.0, hard=True)
        stop music fadeout 2.0

        "Повоевав с гибридом и выпутавшись из его рук Саша прыжками по ступенькам возвращается на первый этаж. {w=0.2}Чуть ли не падая поворачивает налево, хватается за угол стены и запрыгивает на следующие ступени. {w=0.2}Ему нужно на четвертый этаж, к ребятам, в безопасность, узнать что тут происходит."
        
        scene holl with dissolve
        play music "<from 22>sounds/music/Impure Spectrum.mp3" fadein 1.0 fadeout 2.0 volume 0.5

        "Вдали слышится как хрустит стекло и бьются колесики об кафель. {w=0.2}А на лестничном пролете, слышно как Саша скрипит подошвой кроссовок, перепрыгивая ступень за ступенью, поднимаясь выше и выше..."
        
        scene black with Dissolve(0.6)
        jump chapter_2

label chapter_2:
    call chapter_intro(2) from chapter_2_intro_done

    "Недолго Саша прыгал по ступеням. {w=0.2}Спустя пару лестничных пролётов весь воздух покинул лёгкие, и он остановился отдышаться. {w=0.2}Уже медленнее он поднялся на 4-й этаж."

    play sound "sounds/openthedoor.mp3" volume 1.5
    "Рывком открывает дверь и осматривается по обе стороны.{nw}{w=0.2}"
    call hold_narration from hold_door

    stop sound fadeout 1.0
    play silence "sounds/lamps_bzz.mp3" fadein 1.5
    scene right_corridor_4 with Dissolve(0.6)
    pause 1.0
    scene left_corridor_4 with Dissolve(0.6)

    call resume_narration from resume_door
    extend " Свет горит, выглядит безопасно, запах также отсутствует, и ничего не слышно, кроме гудения ламп.{w=0.2}"

    show Sasha_norm with dissolve
    "Саша осторожно проходит на четвёртый этаж, {nw}"

    call hold_narration from hold_door_close
    play sound "sounds/closethedoor.mp3" volume 0.7
    hide Sasha_norm 
    scene left_corridor_4_close
    show Sasha_terror at shake, center
    call resume_narration from resume_door_close

    extend "и дверь сзади с хлопком закрывается, разнося по полу холодный воздух.{w=0.2} Он испуганно подпрыгивает на месте, оборачиваясь."

    show Sasha_terror:
        xalign 0.5
        ease 0.3 xalign 0.0
    pause 0.4
    play sound "sounds/door01.mp3"
    "Саша бросается к двери, с силой дёргает ручку, но та не поддаётся. {w=0.2}Будто заклинила или что-то держит её сзади."

    play sound "sounds/cman_foots.mp3" volume 2.0
    play music "sounds/Comutator`s_bzz.mp3" fadein 1.0 volume 5.0
    "Совсем вскоре из-за двери доносится шум. {w=0.2}Кто-то с топотом проходит к двери и застывает, слышится тихое знакомое гудение. {w=0.2}Саша не рискует пытаться ещё раз открыть дверь."
    stop music fadeout 1.0
    stop sound fadeout 1.0

    "Медленно отходя от чертовой двери, он уходит к 405 кабинету. {nw}{w=0.2}"

    call hold_narration from enter_to_405
    scene 405_cab with Dissolve(0.6)
    call resume_narration from resume_enter_to_405

    extend "Дверь открыта, и, заглянув внутрь, Саша натыкается лишь на пустоту. {w=0.2}Никого. {w=0.2}Просто никого, даже намёка в виде вещей нет или оставленных ключей на столе учителя."

    show Sasha_tired with Dissolve(0.6)

    "Саша оттягивает кофту, пытаясь найти ещё чуток воздуха. {w=0.2}Последний раз он видел людей лишь в автобусе. {w=0.2}Да и не сказать-то прямо, что видел: не смотрел в их лица, они были просто как образы."
    "Но теперь, как бы странно ни звучало, он скучает по этому. {w=0.2}Потому что тогда ничего не угрожало его жизни и он ощущал себя хотя бы нормально. {w=0.2}Он бы всё отдал, чтобы повернуть время вспять и не входить в столь проклятое место."
    "До чего он докатился. {w=0.2}Скучать по забитому автобусу. {w=0.2}Раньше всё было кардинально наоборот."
    
    hide Sasha_tired with Dissolve(0.6)

    "Саша отодвигает первый попавшийся стул и садится. {w=0.2}Спустя долгое время это ощущается как полноценный отдых, ещё бы окно открыть и проветрить тут. {w=0.2}Но, как и на первом этаже, здесь совсем нет окон."
    "Откинувшись на спинку, Саша открывает телефон"

    play sound "sounds/sfx_call.mp3" loop fadeout 1.5
    "Ещё раз пытается позвонить в 112. {w=0.2}{nw}"
    call hold_narration from call
    $ renpy.pause(1.0, hard=True)
    play sound "sounds/bip telephone.mp3" volume 0.5
    call resume_narration from resume_call
    extend "Такая же телефонная агония, звонок сразу сбрасывается. {w=0.2}Открывает чат и там все так же горит плашка «Соединение»."
    stop sound

    "Тогда... Позвонить остальным? {w=0.2}А вдруг возьмут. {w=0.2}Вдруг они спрятались в другом кабинете и не могут связаться. {w=0.2}Тогда почему возьмут трубку? {w=0.2}Да плевать, лишь бы взяли."
    "Хоть кто. {w=0.2}Главное живой и разговорчивый."

    $ called_contacts = set()

    while len(called_contacts) < 3: 
        menu: # Выбор ничего не решает, выводит по порядку заготовленные фразы
            "Кому позвонить?"
            set called_contacts 

            "Нищета":
                pass
            "Ведьма":
                pass
            "Тетка":
                pass

        $ wait_for_call = True
        
        if len(called_contacts) == 1:
            play sound "sounds/sfx_call.mp3" loop fadeout 1.5
            "Набор номера, {w=0.2}гудки... {w=0.2}Ещё гудки... {w=0.2}{nw}"
            call hold_narration from call_1
            play sound "sounds/calls/call_first.mp3" volume 3.0
            call resume_narration from resume_call_1
            extend "И голос: «Набранный номер не существует»."
        elif len(called_contacts) == 2:
            play sound "sounds/calls/call_doors.mp3" volume 3.0
            "Набранный номер не существует. {w=0.2}Проверьте, закрыты ли двери"
        else: 
            play sound "sounds/calls/call_closets.mp3" volume 3.0
            "Набранный номер не существует. {w=0.2}Проверьте шкафы и тумбы"

        $ wait_for_call = False

    show Sasha_angry with Dissolve(0.6)

    "Саша почти что с психу кинул телефон, но сдержался. {w=0.2}Сильнее сжал телефон в руках и посмотрел на своё отражение. {w=0.2}Столь жалкое, что стало тошно от самого себя."

    show Sasha_angry at mini_shake
    "Он попробовал ущипнуть себя. {w=0.2}"

    play sound "sounds/slap.mp3" volume 3.0
    show Sasha_angry at mini_shake
    extend "Ударил по лицу, дёргал волосы."

    hide Sasha_angry
    show sasha_scared
    extend " Нет, не сон. {w=0.2}Хотя это кошмар, раз на то пошло. {w=0.2}Тяжело вздохнув и прикрыв глаза на пару минут, {nw}"

    call hold_narration from close_eye
    scene black with dissolve
    call resume_narration from resume_close_eye

    extend "даже проскочила мысль расплакаться. {w=0.2}"

    
    call hold_narration from slap
    scene 405_cab
    show Sasha_angry at mini_shake, center
    call resume_narration from resume_slap
    play sound "sounds/slap.mp3" volume 3.0
    extend "Саша ещё раз ударил себя по лицу."

    "Надо двигаться дальше, если он хочет жить. {w=0.2}А он ещё как хочет, ему надо дальше заманивать людей в секту безработицы и траты личной жизни на «дерьмо» рогалики»."
    scene left_corridor_4_close with Dissolve(0.6)
    "Нерешительно выходя из кабинета, попутно по десятку раз осматриваясь на предмет опасности, "
    play sound "sounds/door01.mp3"
    extend "Саша пытается попасть в 404. "
    play sound "sounds/door01.mp3" 
    extend "В деканат. {w=0.5}Ни одна из дверей не поддаётся ему."

    scene right_corridor_4 with Dissolve(0.6)
    "Он бредёт в другой конец коридора, мимо остальных кабинетов. {w=0.2}То и дело прислушиваясь к окружающей среде. {w=0.2}Лишь его шорканья и лампы. Вот бы одну из них уже разбить."
    "Дойдя до конца, он стоит напротив выхода на лестницу. {w=0.2}И он слышит."

    play music "sounds/Comutator`s_bzz.mp3" fadeout 1.0 volume 5.0
    "Не людей, а его — {w=0.3}нечто, что можно классифицировать как коммутатормен. {w=0.2}Он слышит, как он гудит, схоже с тем, как у двери другой лестницы. {w=0.2}Только этот будто уставший. {w=0.2}Была б возможность, Саша бы его прибил."
    "И себя. {w=0.2}За то, что поступил сюда, сам же загнал себя в эту ловушку. {w=0.2}Вот что ему делать? {w=0.2}Что?! {w=0.2}Он не способен убить эту штуку, а на первом этаже всё ещё катается эта чокнутая жертва агронома."
    "Саша чисто физически не способен отсюда выбраться. {w=0.2}Тут даже окон нет! {w=0.2}Тут ничего нет, кроме штук, что явно желают его скорой кончины. {w=0.2}Не от своих рук, так от сердечного приступа."
    
    stop music fadeout 1.0
    show sasha_scared with Dissolve(0.6)

    "Резко стало не хватать воздуха."
    play music "sounds/breathing.wav"
    "По ощущениям его поместили в герметичную коробку. {w=0.2}В ней не хватает кислорода, темно и неудобно."
    "Поначалу кажется, что возможно сэкономить кислород. {w=0.2}Всё будет хорошо, он выберется или ему помогут. {w=0.2}Через какое-то время его пропажу заметят, если не уже, то спасение придёт."
    "После — {w=0.3}что он сейчас лишь уснёт. {w=0.2}Человек не способен сразу смириться со своей кончиной. {w=0.2}Он думает, что недолгий сон скосит его время пребывания здесь — в удушливой коробке. {w=0.2}Но он не умрёт, нет."
    "А потом, в самом конце, за каждой стяжкой петли, потрескиванием костей и бульканьем крови — приходит осознание. {w=0.4}Смерть близка."
    "Чаще заглатывает воздух, жмурится, смахивает пот. {w=0.2}Так человек волнуется и пытается свыкнуться с отвратной мыслью. {w=0.2}Но разве это возможно? {w=0.2}Принять такое и продолжать спокойно дышать, не тратя драгоценный воздух в коробке."

    $ renpy.force_autosave(take_screenshot=True, block=True)
    scene black with dissolve
    call breathing_minigame from breathing
    if _return == "lose":
        scene black with Dissolve(0.8)
        window show
        "Навряд ли. {w=0.2}Поэтому в конце концов он задохнется в герметичной коробке."
        $ renpy.end_replay()
        return

    scene right_corridor_4 with Dissolve(0.8) 
    show sasha_scared with Dissolve(0.8)
    window show
    stop music fadeout 1.0

    "Только если хватит сил открыть крышку. {w=0.2}Никто не говорил, что коробка закрыта на замок."
    "Оставаться на открытой местности небезопасно, ему нужно где-то спрятаться."
    "Дверь в 408 кабинет приоткрыта. {w=0.2}Там, наверное, безопасно?"
    scene 408_dark with Dissolve(0.6)
    "Саша осторожно приоткрывает дверь. {w=0.2}Темно, свет выключен. {w=0.3}"
    call hold_narration from lighter
    play sound "sounds/flashlight.mp3" volume 2.0
    scene 408_cab
    call resume_narration from resume_lighter
    extend "Он включает фонарик на телефоне и направляет внутрь. {w=0.2}Просто кабинет."
    stop silence fadeout 1.0

    "Тихо, слишком тихо. {w=0.2}Он даже не слышит гудение ламп, что было фоновым шумом. {w=0.2}Без них стало столь неуютно, что мурашки пробежали табором по его спине. {w=0.2}Сашу передернуло и захотелось выпить чего-нибудь горячего."
    "Он перешагивает порог."

    scene black with Dissolve(0.6)
    "Где я?"

    window hide
    call classroom_maze from room_408
    $ renpy.force_autosave(take_screenshot=True, block=True)
    play silence "sounds/lamps_bzz.mp3" loop fadein 0.8 volume 0.8
    show Sasha_tired with Dissolve(0.6)

    "Выбравшись из кабинета, у Саши сформулировались некоторые вопросы."
    "Он помнит, что до той картофелины мигал свет. {w=0.2}Связано ли это с его попаданием сюда? {w=0.2}До света у него было некомфортное чувство, но он скидывал это на сам колледж."
    "То есть, только войдя в здание он уже попал в это место. {w=0.2}Но почему? {w=0.2}Почему до этого подобного не происходило, никто и не говорил о таком."

    play music "<from 24>sounds/music/Impure Spectrum.mp3" volume 1.5 fadein 1.0 fadeout 1.0
    unknown "Лучше, чем прыгать от одного к другому, давай разберём базу"
    "Раздался голос в глухой тишине коридора."

    hide Sasha_tired
    show Sasha_terror at center, shake

    s "Что? Кто ты?"
    unknown "А кто ты?"
    s "Александр"
    "Недоверчиво ответил Саша, всё ещё судорожно проходя взглядом по помещению. {w=0.2}Пусто."
    unknown "Где ты?"
    "Саша уже хотел было сказать «в колледже», но быстро пресёк эту идею. {w=0.2}Было глупо после стольких метаний с надеждой дать столь наивный ответ."
    s "Не знаю."
    unknown "Ты не знаешь, где ты, где выход, кто эти твари, где твои друзья. {w=0.2}Ты веришь в счастливый конец?"
    s "Да."

    if sanity == 0:
        play sound "sounds/min_laught.mp3"
    else:
        play sound "sounds/laught.wav"

    "По коридору пронёсся смех. {w=0.2}Весь этот диалог напоминал те самые пафосные сцены злодеев, только это не он. {w=0.2}Это откровенная насмешка над судьбой Саши."
    unknown "Хорошо, и что же ты сделаешь для него?"
    s "В смысле?"
    "Поразительно, как Саша не видел собеседника, но отчётливо слышал, как тот пытается сдержать смех."
    unknown "Ты думаешь, что выберешься отсюда без особых усилий? {w=0.2}Ты идиот?"
    s "А что мне делать? {w=0.2}У меня нет ни зацепок, ни уверенности, что не сдохну в следующий момент!"

    "Голос затих. {nw} "
    show right_corridor_4 at lamp_blink
    show Sasha_terror at lamp_blink
    extend "Мигнул свет."

    unknown "Начинается"
    "Cпокойно отреагировал собеседник. "
    s "Что начинается?!"

    show right_corridor_4 at lamp_blink
    show Sasha_terror at lamp_blink
    "Второй раз. {w=0.2}Саша стал дёргать ручки дверей: "
    play sound "sounds/door01.mp3"
    extend "412, "
    play sound "sounds/door01.mp3"
    extend "411, "
    play sound "sounds/door01.mp3"
    extend "408..."
    "Ни одна не поддавалась. {w=0.2}В коридоре всё так же не было чужих звуков."
    
    unknown "Казнь непутевого студента."
    s "Какая к черту казнь?!"
    unknown "Ты буквально стоишь посреди открытой местности, как идеальная мишень."

    show right_corridor_4 at lamp_blink
    show Sasha_terror at lamp_blink
    scene right_corridor_4_dark
    show dark_terror_scared
    "Третий раз мигнуло. {w=0.2}Всё потухло."
    scene 405_cab with Dissolve(0.6)
    play sound "sounds/closethedoor.mp3"

    "Наконец-то Саша добрался до 405, где дверь осталась открытой. {w=0.2}С хлопком он закрыл её."
    "В кабинете Саша включил свет и спрятался под учительский стол."
    "Стал считать время. {w=0.5}Минута, две минуты. {w=0.2}Когда он должен выйти? {w=0.2}Как ему вообще выйти? {w=0.2}Три минуты. {w=0.2}Ноги начинали затекать и больно ныть. "
    unknown "Вспомни, когда вернулся свет прошлый раз."
    "Раздался тот же голос, что был в коридоре."
    "Саша стал вспомнить и решив, что если не проверит, то помрет здесь согнутый в три погибели."
    
    show Sasha_terror with dissolve
    "Вытащив себя из скрученного положения и немного размявшись, Саша выглянул из-за двери и увидел, лишь на пару мгновений."
    play sound "sounds/drugs.mp3"
    scene bloody_corridor with dissolve
    "Как кто-то тащит тело. {w=0.}Саша не увидел носильщика, но увидел верхнюю часть тела. {w=0.2}Оно было знакомым, лица Саша не увидел, но сердце все равно упало в пятки."
    scene blood with dissolve
    "Главное руки жертвы были измазаны в чем-то. {w=0.2}Не кровь, но схожее. {w=0.2}Саша вышел из кабинета и пригляделся к оставленному следу. {w=0.2}Что-то темно бордовое и запахом плесени."
    scene exit4 with dissolve
    "Посветив на лестничный проем, Саша не увидел помех. {w=0.2}Выждав пару минут, никто на него не прыгнул, так что он осторожно шагнул во тьму пролета."
    stop sound
    stop music
    stop silence 
    call screen to_be_continued
    $ renpy.end_replay()
    return

# Mandarin course content. Pinyin is written as pronounced for 一 and 不 (yí ge, bú shì);
# 3rd-tone pairs keep textbook marks (nǐ hǎo) and the narration explains the change.
# item: (hanzi, pinyin, english, [build-up chunks from the end as (hanzi, pinyin, english)], note-or-None)
# dialog: (speaker, hanzi, pinyin, english); speaker 'A' = the other person (female voice), 'B' = you (male voice)
L = []
def lesson(id, title, zh, py, goal, items, dialog, pre=None, post=None):
    L.append(dict(id=id, title=title, zh=zh, py=py, goal=goal, items=items, dialog=dialog, pre=pre or [], post=post or []))

# ---------------------------------------------------------------- 1
lesson('L01', 'Hello, and the four tones', '你好', 'nǐ hǎo',
 'Hear the four tones, then greet someone and say your name.',
 pre=[
  ('n', "Mandarin uses tones. The same syllable said with a different pitch shape is a different word. There are four main tones. Listen, and repeat each one, copying the shape of the voice."),
  ('n', "Tone one is high and flat, like holding a note."), ('say', '汤', 'tāng', 'soup'),
  ('n', "Tone two rises, like asking, what?"), ('say', '糖', 'táng', 'sugar'),
  ('n', "Tone three goes low. Let your voice sink down, and maybe come back up a little at the end."), ('say', '躺', 'tǎng', 'to lie down'),
  ('n', "Tone four falls sharply, like a firm no."), ('say', '烫', 'tàng', 'hot to the touch'),
  ('n', "Now all four in a row. Repeat after her."), ('say', '汤，糖，躺，烫', 'tāng, táng, tǎng, tàng', None),
  ('n', "Once more, with a different syllable."), ('say', '妈，麻，马，骂', 'mā, má, mǎ, mà', 'mom, numb, horse, scold'),
 ],
 items=[
  ('你好', 'nǐ hǎo', 'hello', [('好', 'hǎo', 'good'), ('你好', 'nǐ hǎo', 'hello')],
   "Both syllables are tone three, but when two tone threes meet, the first one rises, so it sounds like ní hǎo."),
  ('我叫泰勒', 'wǒ jiào Tàilè', 'my name is Tyler', [('泰勒', 'Tàilè', 'Tyler'), ('叫泰勒', 'jiào Tàilè', 'am called Tyler'), ('我叫泰勒', 'wǒ jiào Tàilè', 'my name is Tyler')],
   "Wǒ means I. Jiào means to be called. Notice jiào falls sharply: tone four."),
  ('你叫什么名字？', 'nǐ jiào shénme míngzi?', 'what’s your name?', [('名字', 'míngzi', 'name'), ('什么名字', 'shénme míngzi', 'what name'), ('你叫什么名字？', 'nǐ jiào shénme míngzi?', 'what’s your name?')],
   "Shénme means what. The second syllable of shénme and of míngzi is light and short: a neutral tone with no shape of its own."),
  ('很高兴认识你', 'hěn gāoxìng rènshi nǐ', 'nice to meet you', [('认识你', 'rènshi nǐ', 'to meet you'), ('高兴认识你', 'gāoxìng rènshi nǐ', 'glad to meet you'), ('很高兴认识你', 'hěn gāoxìng rènshi nǐ', 'very glad to meet you')], None),
  ('我也是', 'wǒ yě shì', 'me too', [('也是', 'yě shì', 'also am'), ('我也是', 'wǒ yě shì', 'me too')],
   "Wǒ yě: two tone threes again, so wǒ rises a little."),
 ],
 dialog=[('A', '你好！', 'Nǐ hǎo!', 'Hello!'), ('B', '你好！', 'Nǐ hǎo!', 'Hello!'),
  ('A', '我叫王丽。你叫什么名字？', 'Wǒ jiào Wáng Lì. Nǐ jiào shénme míngzi?', 'I’m Wang Li. What’s your name?'),
  ('B', '我叫泰勒。', 'Wǒ jiào Tàilè.', 'My name is Tyler.'),
  ('A', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', 'Nice to meet you.'),
  ('B', '我也是。', 'Wǒ yě shì.', 'Me too.')])

# ---------------------------------------------------------------- 2
lesson('L02', 'Thanks, sorry, and how are you', '谢谢', 'xièxie',
 'Thank people, apologize, and ask how someone is.',
 pre=[('n', "Quick tone warm-up. Repeat each pair."), ('say', '谢谢', 'xièxie', 'thank you'), ('say', '再见', 'zàijiàn', 'goodbye'), ('say', '没事', 'méi shì', 'it’s nothing')],
 items=[
  ('谢谢', 'xièxie', 'thank you', [], "The first xiè falls, the second is light and short."),
  ('不客气', 'bú kèqi', 'you’re welcome', [('客气', 'kèqi', 'polite'), ('不客气', 'bú kèqi', 'you’re welcome')],
   "Bù normally falls, but before another falling tone it changes to rise: bú kèqi. Literally, don’t be polite."),
  ('你最近怎么样？', 'nǐ zuìjìn zěnmeyàng?', 'how have you been lately?', [('怎么样', 'zěnmeyàng', 'how is it'), ('最近怎么样', 'zuìjìn zěnmeyàng', 'how is it lately'), ('你最近怎么样？', 'nǐ zuìjìn zěnmeyàng?', 'how have you been lately?')],
   "This sounds more natural among friends than the textbook nǐ hǎo ma."),
  ('挺好的，你呢？', 'tǐng hǎo de, nǐ ne?', 'pretty good, and you?', [('你呢', 'nǐ ne', 'and you?'), ('挺好的', 'tǐng hǎo de', 'pretty good'), ('挺好的，你呢？', 'tǐng hǎo de, nǐ ne?', 'pretty good, and you?')],
   "Ne bounces a question back: and you?"),
  ('有点儿忙', 'yǒudiǎnr máng', 'a bit busy', [('忙', 'máng', 'busy'), ('有点儿忙', 'yǒudiǎnr máng', 'a bit busy')],
   "In Beijing you’ll hear yǒudiǎnr with an r sound; in Shanghai many people just say yǒudiǎn."),
  ('不好意思', 'bù hǎoyìsi', 'sorry, excuse me', [('意思', 'yìsi', 'meaning'), ('好意思', 'hǎoyìsi', ''), ('不好意思', 'bù hǎoyìsi', 'sorry, excuse me')],
   "The everyday sorry: for bumping into someone, being late, or getting someone’s attention."),
  ('没事', 'méi shì', 'no problem, it’s fine', [('没事', 'méi shì', 'no problem')], None),
 ],
 dialog=[('A', '泰勒！你最近怎么样？', 'Tàilè! Nǐ zuìjìn zěnmeyàng?', 'Tyler! How have you been?'),
  ('B', '挺好的，你呢？', 'Tǐng hǎo de, nǐ ne?', 'Pretty good, and you?'),
  ('A', '有点儿忙。', 'Yǒudiǎnr máng.', 'A bit busy.'),
  ('B', '不好意思，我来晚了。', 'Bù hǎoyìsi, wǒ lái wǎn le.', 'Sorry I’m late.'),
  ('A', '没事！', 'Méi shì!', 'No problem!'),
  ('B', '谢谢。', 'Xièxie.', 'Thanks.'),
  ('A', '不客气。', 'Bú kèqi.', 'You’re welcome.')],
 post=[('ask', 'Say: sorry I’m late.', '不好意思，我来晚了。', 'bù hǎoyìsi, wǒ lái wǎn le', 'sorry I’m late')])

# ---------------------------------------------------------------- 3
lesson('L03', 'Where you’re from and what you do', '工作', 'gōngzuò',
 'Say where you’re from and what you do, and ask others.',
 pre=[('n', "Warm-up. Two tone ones in a row stay high and level."), ('say', '咖啡', 'kāfēi', 'coffee'), ('say', '公司', 'gōngsī', 'company'),
      ('n', "Tone one then tone two: high, then rising higher."), ('say', '中国', 'Zhōngguó', 'China')],
 items=[
  ('我是美国人', 'wǒ shì Měiguó rén', 'I’m American', [('人', 'rén', 'person'), ('美国人', 'Měiguó rén', 'American'), ('是美国人', 'shì Měiguó rén', 'am American'), ('我是美国人', 'wǒ shì Měiguó rén', 'I’m American')],
   "Měiguó is America, rén is person."),
  ('你是哪里人？', 'nǐ shì nǎlǐ rén?', 'where are you from?', [('哪里人', 'nǎlǐ rén', 'person from where'), ('你是哪里人？', 'nǐ shì nǎlǐ rén?', 'where are you from?')],
   "Nǎlǐ means where. You’ll hear it with a rising first syllable: nálǐ."),
  ('我是上海人', 'wǒ shì Shànghǎi rén', 'I’m from Shanghai', [('上海人', 'Shànghǎi rén', 'Shanghainese'), ('我是上海人', 'wǒ shì Shànghǎi rén', 'I’m from Shanghai')], None),
  ('你做什么工作？', 'nǐ zuò shénme gōngzuò?', 'what do you do for work?', [('工作', 'gōngzuò', 'work'), ('做什么工作', 'zuò shénme gōngzuò', 'do what work'), ('你做什么工作？', 'nǐ zuò shénme gōngzuò?', 'what do you do for work?')], None),
  ('我是工程师', 'wǒ shì gōngchéngshī', 'I’m an engineer', [('工程师', 'gōngchéngshī', 'engineer'), ('我是工程师', 'wǒ shì gōngchéngshī', 'I’m an engineer')], None),
  ('我在一家人工智能公司工作', 'wǒ zài yì jiā réngōng zhìnéng gōngsī gōngzuò', 'I work at an AI company', [('人工智能', 'réngōng zhìnéng', 'artificial intelligence'), ('一家人工智能公司', 'yì jiā réngōng zhìnéng gōngsī', 'an AI company'), ('在一家人工智能公司工作', 'zài yì jiā réngōng zhìnéng gōngsī gōngzuò', 'work at an AI company'), ('我在一家人工智能公司工作', 'wǒ zài yì jiā réngōng zhìnéng gōngsī gōngzuò', 'I work at an AI company')],
   "Réngōng zhìnéng is artificial intelligence; many people also just say A I. Zài means at, and the place comes before the verb: I, at an AI company, work. Jiā is the counting word for companies and shops."),
 ],
 dialog=[('A', '你是哪里人？', 'Nǐ shì nǎlǐ rén?', 'Where are you from?'),
  ('B', '我是美国人。你呢？', 'Wǒ shì Měiguó rén. Nǐ ne?', 'I’m American. And you?'),
  ('A', '我是上海人。你做什么工作？', 'Wǒ shì Shànghǎi rén. Nǐ zuò shénme gōngzuò?', 'I’m from Shanghai. What do you do?'),
  ('B', '我是工程师，我在一家人工智能公司工作。', 'Wǒ shì gōngchéngshī, wǒ zài yì jiā réngōng zhìnéng gōngsī gōngzuò.', 'I’m an engineer. I work at an AI company.'),
  ('A', '哇，厉害！', 'Wa, lìhai!', 'Wow, impressive!')])

# ---------------------------------------------------------------- 4
lesson('L04', 'Let’s eat', '吃饭', 'chīfàn',
 'Suggest getting food, say what you want, and react to it.',
 pre=[('n', "Warm-up with tone two then tone three, and tone three then tone one."), ('say', '朋友', 'péngyou', 'friend'), ('say', '北京', 'Běijīng', 'Beijing'), ('say', '好吃', 'hǎochī', 'tasty')],
 items=[
  ('你饿了吗？', 'nǐ è le ma?', 'are you hungry?', [('饿了', 'è le', 'hungry now'), ('你饿了吗？', 'nǐ è le ma?', 'are you hungry?')],
   "Ma at the end turns a sentence into a yes-or-no question. Le shows a new situation: you’ve become hungry."),
  ('我饿死了', 'wǒ è sǐ le', 'I’m starving', [('饿死了', 'è sǐ le', 'starving'), ('我饿死了', 'wǒ è sǐ le', 'I’m starving')],
   "Literally, hungry to death. Very common, very casual."),
  ('我们去吃饭吧', 'wǒmen qù chīfàn ba', 'let’s go eat', [('吃饭', 'chīfàn', 'eat a meal'), ('去吃饭', 'qù chīfàn', 'go eat'), ('我们去吃饭吧', 'wǒmen qù chīfàn ba', 'let’s go eat')],
   "Ba at the end makes a suggestion: let’s."),
  ('你想吃什么？', 'nǐ xiǎng chī shénme?', 'what do you want to eat?', [('吃什么', 'chī shénme', 'eat what'), ('想吃什么', 'xiǎng chī shénme', 'want to eat what'), ('你想吃什么？', 'nǐ xiǎng chī shénme?', 'what do you want to eat?')],
   "Notice the question word stays where the answer would go: you want to eat what?"),
  ('我想吃饺子', 'wǒ xiǎng chī jiǎozi', 'I want dumplings', [('饺子', 'jiǎozi', 'dumplings'), ('吃饺子', 'chī jiǎozi', 'eat dumplings'), ('我想吃饺子', 'wǒ xiǎng chī jiǎozi', 'I want dumplings')],
   "Wǒ xiǎng: two tone threes, so wǒ rises."),
  ('随便', 'suíbiàn', 'whatever, anything’s fine', [], "Useful, but your friends may tease you for not choosing."),
  ('太好吃了！', 'tài hǎochī le!', 'this is so good!', [('好吃', 'hǎochī', 'tasty'), ('太好吃了', 'tài hǎochī le', 'so tasty')],
   "Tài … le means too, or so: tài hǎochī le."),
  ('干杯！', 'gānbēi!', 'cheers!', [], "Literally, dry the cup."),
 ],
 dialog=[('A', '你饿了吗？', 'Nǐ è le ma?', 'Are you hungry?'),
  ('B', '我饿死了。我们去吃饭吧。', 'Wǒ è sǐ le. Wǒmen qù chīfàn ba.', 'I’m starving. Let’s go eat.'),
  ('A', '好啊。你想吃什么？', 'Hǎo a. Nǐ xiǎng chī shénme?', 'Sure. What do you want to eat?'),
  ('B', '我想吃饺子。', 'Wǒ xiǎng chī jiǎozi.', 'I want dumplings.'),
  ('A', '怎么样？好吃吗？', 'Zěnmeyàng? Hǎochī ma?', 'So? Is it good?'),
  ('B', '太好吃了！干杯！', 'Tài hǎochī le! Gānbēi!', 'It’s so good! Cheers!')])

# ---------------------------------------------------------------- 5
lesson('L05', 'Numbers and ordering coffee', '一杯咖啡', 'yì bēi kāfēi',
 'Count to ten, order a drink, and pay with your phone.',
 pre=[('n', "Numbers one to ten. Repeat each one."),
  ('say', '一，二，三', 'yī, èr, sān', 'one, two, three'), ('say', '四，五，六', 'sì, wǔ, liù', 'four, five, six'),
  ('say', '七，八，九，十', 'qī, bā, jiǔ, shí', 'seven, eight, nine, ten'),
  ('n', "Notice four, sì, falls, while ten, shí, rises. Keep them apart: they are easy to mix up.")],
 items=[
  ('我要一杯咖啡', 'wǒ yào yì bēi kāfēi', 'I’d like a coffee', [('咖啡', 'kāfēi', 'coffee'), ('一杯咖啡', 'yì bēi kāfēi', 'a cup of coffee'), ('要一杯咖啡', 'yào yì bēi kāfēi', 'want a cup of coffee'), ('我要一杯咖啡', 'wǒ yào yì bēi kāfēi', 'I’d like a coffee')],
   "Bēi is the counting word for cups. Yī, one, rises to yí before a falling tone, and falls to yì before the other tones, as in yì bēi."),
  ('两杯拿铁', 'liǎng bēi nátiě', 'two lattes', [('拿铁', 'nátiě', 'latte'), ('两杯拿铁', 'liǎng bēi nátiě', 'two lattes')],
   "When counting things, two is liǎng, not èr."),
  ('冰的', 'bīng de', 'iced', [], "Hot is rè de."),
  ('多少钱？', 'duōshao qián?', 'how much is it?', [('钱', 'qián', 'money'), ('多少钱', 'duōshao qián', 'how much money')], None),
  ('三十五块', 'sānshíwǔ kuài', 'thirty-five yuan', [('块', 'kuài', 'yuan'), ('三十五块', 'sānshíwǔ kuài', 'thirty-five yuan')],
   "Thirty-five is three tens five: sān shí wǔ. In speech, money is kuài."),
  ('可以扫码吗？', 'kěyǐ sǎo mǎ ma?', 'can I scan to pay?', [('扫码', 'sǎo mǎ', 'scan the code'), ('可以扫码吗', 'kěyǐ sǎo mǎ ma', 'can I scan the code?')],
   "In mainland China almost everyone pays by scanning a QR code with WeChat or Alipay."),
  ('打包', 'dǎbāo', 'to go', [], "Literally, pack it up. Also used for leftovers."),
 ],
 dialog=[('A', '你好，要喝什么？', 'Nǐ hǎo, yào hē shénme?', 'Hi, what would you like to drink?'),
  ('B', '我要一杯咖啡，冰的。', 'Wǒ yào yì bēi kāfēi, bīng de.', 'A coffee, iced.'),
  ('A', '好的。在这儿喝还是打包？', 'Hǎo de. Zài zhèr hē háishi dǎbāo?', 'Okay. For here or to go?'),
  ('B', '打包。多少钱？', 'Dǎbāo. Duōshao qián?', 'To go. How much?'),
  ('A', '二十八块。', 'Èrshíbā kuài.', 'Twenty-eight yuan.'),
  ('B', '可以扫码吗？', 'Kěyǐ sǎo mǎ ma?', 'Can I scan to pay?'),
  ('A', '可以，扫这里。', 'Kěyǐ, sǎo zhèlǐ.', 'Sure, scan here.')])

# ---------------------------------------------------------------- 6
lesson('L06', 'Making plans', '有空吗', 'yǒu kòng ma',
 'Ask if someone is free, suggest a plan, and agree on a time.',
 pre=[('n', "Days of the week are just numbers. Week is xīngqī. Monday is week-one, Tuesday is week-two."),
  ('say', '星期一', 'xīngqī yī', 'Monday'), ('say', '星期五', 'xīngqī wǔ', 'Friday'), ('say', '周末', 'zhōumò', 'the weekend')],
 items=[
  ('这个周末你有空吗？', 'zhège zhōumò nǐ yǒu kòng ma?', 'are you free this weekend?', [('有空吗', 'yǒu kòng ma', 'free?'), ('你有空吗', 'nǐ yǒu kòng ma', 'are you free?'), ('这个周末你有空吗？', 'zhège zhōumò nǐ yǒu kòng ma?', 'are you free this weekend?')],
   "Time words come early in the sentence: this weekend, you have free time?"),
  ('我们一起去吃火锅吧', 'wǒmen yìqǐ qù chī huǒguō ba', 'let’s go have hot pot together', [('火锅', 'huǒguō', 'hot pot'), ('吃火锅', 'chī huǒguō', 'eat hot pot'), ('一起去吃火锅吧', 'yìqǐ qù chī huǒguō ba', 'let’s go have hot pot together'), ('我们一起去吃火锅吧', 'wǒmen yìqǐ qù chī huǒguō ba', 'let’s go have hot pot together')],
   "Yìqǐ means together."),
  ('好啊', 'hǎo a', 'sure, sounds good', [], None),
  ('不好意思，我有事', 'bù hǎoyìsi, wǒ yǒu shì', 'sorry, I have something on', [('我有事', 'wǒ yǒu shì', 'I have something on'), ('不好意思，我有事', 'bù hǎoyìsi, wǒ yǒu shì', 'sorry, I have something on')],
   "A polite, vague way to say no."),
  ('几点？', 'jǐ diǎn?', 'what time?', [], "Jǐ diǎn: two tone threes, so jǐ rises."),
  ('晚上七点', 'wǎnshang qī diǎn', 'seven in the evening', [('七点', 'qī diǎn', 'seven o’clock'), ('晚上七点', 'wǎnshang qī diǎn', 'seven in the evening')], None),
  ('到时候见', 'dào shíhou jiàn', 'see you then', [('见', 'jiàn', 'see'), ('到时候见', 'dào shíhou jiàn', 'see you then')], None),
 ],
 dialog=[('B', '这个周末你有空吗？', 'Zhège zhōumò nǐ yǒu kòng ma?', 'Are you free this weekend?'),
  ('A', '星期六有事，星期天有空。', 'Xīngqī liù yǒu shì, xīngqī tiān yǒu kòng.', 'Saturday I’m busy, Sunday I’m free.'),
  ('B', '我们一起去吃火锅吧。', 'Wǒmen yìqǐ qù chī huǒguō ba.', 'Let’s go have hot pot.'),
  ('A', '好啊！几点？', 'Hǎo a! Jǐ diǎn?', 'Sure! What time?'),
  ('B', '晚上七点，怎么样？', 'Wǎnshang qī diǎn, zěnmeyàng?', 'Seven in the evening, how’s that?'),
  ('A', '没问题。到时候见！', 'Méi wèntí. Dào shíhou jiàn!', 'No problem. See you then!')])

# ---------------------------------------------------------------- 7
lesson('L07', 'Getting around', '在哪儿', 'zài nǎr',
 'Ask where things are, and understand left, right and straight.',
 pre=[('n', "Warm-up. Left and right."), ('say', '左边', 'zuǒbian', 'the left'), ('say', '右边', 'yòubian', 'the right'), ('say', '一直走', 'yìzhí zǒu', 'go straight')],
 items=[
  ('洗手间在哪儿？', 'xǐshǒujiān zài nǎr?', 'where’s the restroom?', [('在哪儿', 'zài nǎr', 'is where'), ('洗手间在哪儿？', 'xǐshǒujiān zài nǎr?', 'where’s the restroom?')],
   "Nǎr is the Beijing way to say where. In Shanghai you’ll often hear zài nǎlǐ."),
  ('地铁站怎么走？', 'dìtiě zhàn zěnme zǒu?', 'how do I get to the subway?', [('怎么走', 'zěnme zǒu', 'how to go'), ('地铁站', 'dìtiě zhàn', 'subway station'), ('地铁站怎么走？', 'dìtiě zhàn zěnme zǒu?', 'how do I get to the subway?')], None),
  ('远吗？', 'yuǎn ma?', 'is it far?', [], "The answer might be bù yuǎn, not far, or hěn jìn, very close."),
  ('往左拐', 'wǎng zuǒ guǎi', 'turn left', [('左拐', 'zuǒ guǎi', 'left turn'), ('往左拐', 'wǎng zuǒ guǎi', 'turn left')],
   "Three tone threes in a row! The first two rise a little: wáng zuó guǎi. Don’t worry about precision; just keep it smooth."),
  ('我迷路了', 'wǒ mílù le', 'I’m lost', [('迷路了', 'mílù le', 'lost'), ('我迷路了', 'wǒ mílù le', 'I’m lost')], None),
  ('师傅，去这个地方', 'shīfu, qù zhège dìfang', 'driver, to this place please', [('这个地方', 'zhège dìfang', 'this place'), ('去这个地方', 'qù zhège dìfang', 'go to this place'), ('师傅，去这个地方', 'shīfu, qù zhège dìfang', 'driver, to this place please')],
   "Shīfu is a respectful way to address a driver or a skilled worker. Point at the map on your phone and say this."),
 ],
 dialog=[('B', '不好意思，地铁站怎么走？', 'Bù hǎoyìsi, dìtiě zhàn zěnme zǒu?', 'Excuse me, how do I get to the subway?'),
  ('A', '一直走，然后往左拐。', 'Yìzhí zǒu, ránhòu wǎng zuǒ guǎi.', 'Go straight, then turn left.'),
  ('B', '远吗？', 'Yuǎn ma?', 'Is it far?'),
  ('A', '不远，走五分钟就到了。', 'Bù yuǎn, zǒu wǔ fēnzhōng jiù dào le.', 'Not far, five minutes on foot.'),
  ('B', '谢谢！', 'Xièxie!', 'Thanks!')])

# ---------------------------------------------------------------- 8
lesson('L08', 'At a friend’s dinner', '多吃点儿', 'duō chī diǎnr',
 'Be a good guest: compliments, refusing politely, and toasts.',
 pre=[('n', "Warm-up. Listen for the neutral tones, short and light."), ('say', '东西', 'dōngxi', 'things, stuff'), ('say', '客气', 'kèqi', 'polite'), ('say', '舒服', 'shūfu', 'comfortable')],
 items=[
  ('你家真漂亮', 'nǐ jiā zhēn piàoliang', 'your place is really nice', [('漂亮', 'piàoliang', 'pretty'), ('真漂亮', 'zhēn piàoliang', 'really pretty'), ('你家真漂亮', 'nǐ jiā zhēn piàoliang', 'your place is really nice')], None),
  ('一点儿小礼物', 'yìdiǎnr xiǎo lǐwù', 'a little gift', [('礼物', 'lǐwù', 'gift'), ('小礼物', 'xiǎo lǐwù', 'little gift'), ('一点儿小礼物', 'yìdiǎnr xiǎo lǐwù', 'a little gift')],
   "Say this as you hand over a gift. Your host will probably protest. That’s normal."),
  ('多吃点儿', 'duō chī diǎnr', 'eat more!', [], "Hosts say this constantly. You’ll hear it more than you say it."),
  ('我吃饱了', 'wǒ chī bǎo le', 'I’m full', [('吃饱了', 'chī bǎo le', 'full'), ('我吃饱了', 'wǒ chī bǎo le', 'I’m full')], None),
  ('你做的菜太好吃了', 'nǐ zuò de cài tài hǎochī le', 'your cooking is so good', [('太好吃了', 'tài hǎochī le', 'so good'), ('你做的菜', 'nǐ zuò de cài', 'the food you made'), ('你做的菜太好吃了', 'nǐ zuò de cài tài hǎochī le', 'your cooking is so good')],
   "De links a description to a noun: the dishes you made."),
  ('祝你身体健康', 'zhù nǐ shēntǐ jiànkāng', 'to your health', [('健康', 'jiànkāng', 'healthy'), ('身体健康', 'shēntǐ jiànkāng', 'good health'), ('祝你身体健康', 'zhù nǐ shēntǐ jiànkāng', 'wishing you good health')],
   "A classic toast, especially to someone older."),
 ],
 dialog=[('A', '欢迎欢迎！快进来。', 'Huānyíng huānyíng! Kuài jìnlái.', 'Welcome! Come in.'),
  ('B', '你家真漂亮。这是一点儿小礼物。', 'Nǐ jiā zhēn piàoliang. Zhè shì yìdiǎnr xiǎo lǐwù.', 'Your place is lovely. Here’s a little gift.'),
  ('A', '哎呀，太客气了！来，多吃点儿。', 'Āiyā, tài kèqi le! Lái, duō chī diǎnr.', 'Oh, you shouldn’t have! Come, eat up.'),
  ('B', '你做的菜太好吃了。', 'Nǐ zuò de cài tài hǎochī le.', 'Your cooking is so good.'),
  ('A', '再来一点儿吧？', 'Zài lái yìdiǎnr ba?', 'Have a little more?'),
  ('B', '不了，我吃饱了。谢谢！', 'Bù le, wǒ chī bǎo le. Xièxie!', 'No thanks, I’m full. Thank you!')])

# Tone coach drills: (hanzi, pinyin, english)
SINGLE = [('汤', 'tāng', 'soup'), ('糖', 'táng', 'sugar'), ('躺', 'tǎng', 'lie down'), ('烫', 'tàng', 'hot'),
          ('妈', 'mā', 'mom'), ('麻', 'má', 'numb'), ('马', 'mǎ', 'horse'), ('骂', 'mà', 'scold'),
          ('八', 'bā', 'eight'), ('拔', 'bá', 'pull out'), ('把', 'bǎ', 'handle'), ('爸', 'bà', 'dad')]
PAIRS = [('咖啡', 'kāfēi', 'coffee'), ('中国', 'Zhōngguó', 'China'), ('开始', 'kāishǐ', 'begin'), ('生日', 'shēngrì', 'birthday'),
         ('明天', 'míngtiān', 'tomorrow'), ('学习', 'xuéxí', 'study'), ('苹果', 'píngguǒ', 'apple'), ('学校', 'xuéxiào', 'school'),
         ('北京', 'Běijīng', 'Beijing'), ('美国', 'Měiguó', 'America'), ('你好', 'nǐ hǎo', 'hello'), ('可是', 'kěshì', 'but'),
         ('上班', 'shàngbān', 'go to work'), ('不行', 'bùxíng', 'no way'), ('下午', 'xiàwǔ', 'afternoon'), ('再见', 'zàijiàn', 'goodbye')]

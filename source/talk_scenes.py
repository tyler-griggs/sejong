# Talk-mode scenes. ('o', ko, en) = the other person speaks.
# ('me', cue, ko, en) = your turn: English cue, pause, then one natural way to say it.
# ('o2', ko, en) = a second other person (uses the second voice).
S = []
def scene(id, lv, reg, t, te, who, setup, lines): S.append(dict(id=id, lv=lv, reg=reg, t=t, te=te, who=who, setup=setup, lines=lines))

scene('t01', 1, '반말', '저녁 뭐 먹지?', 'What’s for dinner?', 'Your wife',
 'You just got home. Your wife is on the couch, hungry and undecided.', [
 ('o', '왔어? 오늘 저녁 뭐 먹지?', 'You’re home? What should we have for dinner?'),
 ('me', 'Ask what she feels like eating.', '너는 뭐 먹고 싶어?', 'What do you feel like?'),
 ('o', '음… 잘 모르겠어. 아무거나 괜찮아.', 'Hmm… I don’t know. Anything’s fine.'),
 ('me', 'Suggest kimchi stew.', '그럼 김치찌개 어때?', 'Then how about kimchi stew?'),
 ('o', '좋아! 근데 김치가 조금밖에 없어.', 'Sounds good! But we only have a little kimchi.'),
 ('me', 'Say you’ll go to the mart and buy some.', '그럼 내가 마트 가서 사 올게.', 'Then I’ll go to the mart and get some.'),
 ('o', '진짜? 고마워. 가는 김에 두부도 사 와.', 'Really? Thanks. While you’re there, get some tofu too.'),
 ('me', 'Say okay, and ask if she needs anything else.', '알겠어. 또 필요한 거 있어?', 'Okay. Need anything else?'),
 ('o', '아, 우유도 다 떨어졌어.', 'Oh, we’re out of milk too.'),
 ('me', 'Say okay, you’ll be right back.', '알았어, 금방 갔다 올게.', 'Got it, I’ll be right back.'),
])

scene('t02', 1, '존댓말', '어머님 전화', 'A call with 어머님', 'Your mother-in-law',
 'Your phone rings. It’s your mother-in-law.', [
 ('o', '여보세요? 우리 사위, 잘 지내?', 'Hello? My son-in-law, are you doing well?'),
 ('me', 'Say hello and that you’re doing well.', '네, 어머님. 잘 지내요.', 'Yes, mother. I’m doing well.'),
 ('o', '요즘 많이 바쁘지? 밥은 잘 먹고 다녀?', 'You must be busy these days. Are you eating well?'),
 ('me', 'Say yes, you’re eating well, and ask if she has eaten.', '네, 잘 먹고 있어요. 어머님은 식사하셨어요?', 'Yes, I’m eating well. Have you eaten, mother?'),
 ('o', '응, 아까 먹었어. 날씨가 추워졌는데 감기 조심해.', 'Yes, I ate earlier. It’s gotten cold — watch out for colds.'),
 ('me', 'Thank her and tell her to take care of her health too.', '감사합니다. 어머님도 건강 조심하세요.', 'Thank you. Please take care of your health too.'),
 ('o', '그래. 이번 주말에 집에 올 거야?', 'Okay. Are you coming over this weekend?'),
 ('me', 'Say yes, you’ll go on Saturday.', '네, 토요일에 갈게요.', 'Yes, we’ll come on Saturday.'),
 ('o', '잘됐다. 맛있는 거 해 놓을게.', 'Great. I’ll make something tasty.'),
 ('me', 'Say thank you and that you’ll see her then.', '감사합니다. 그때 뵐게요.', 'Thank you. See you then.'),
])

scene('t03', 1, '존댓말', '카페에서', 'At the café', 'A barista',
 'You walk up to the counter of a busy café.', [
 ('o', '어서 오세요. 주문하시겠어요?', 'Welcome. Ready to order?'),
 ('me', 'Order one iced Americano.', '아이스 아메리카노 한 잔 주세요.', 'One iced Americano, please.'),
 ('o', '사이즈는 어떻게 해 드릴까요?', 'What size would you like?'),
 ('me', 'Say a large, please.', '큰 걸로 주세요.', 'A large one, please.'),
 ('o', '드시고 가세요? 아니면 가져가세요?', 'For here, or to go?'),
 ('me', 'Say it’s to go.', '가져갈게요.', 'To go.'),
 ('o', '네. 포인트 적립하시겠어요?', 'Okay. Would you like to collect points?'),
 ('me', 'Say no, that’s okay.', '아니요, 괜찮아요.', 'No, that’s okay.'),
 ('o', '사천오백 원입니다. 카드 여기 꽂아 주세요.', 'That’s 4,500 won. Please insert your card here.'),
 ('me', 'Ask if they have a restroom.', '혹시 화장실 있어요?', 'Is there a restroom, by any chance?'),
 ('o', '네, 나가셔서 왼쪽이에요. 비밀번호는 영수증에 있어요.', 'Yes, out the door and to the left. The code is on the receipt.'),
 ('me', 'Thank them.', '감사합니다.', 'Thank you.'),
])

scene('t04', 1, '반말', '열쇠 어디 갔지?', 'Where did the keys go?', 'Your wife',
 'You’re about to head out, and you can’t find the car key.', [
 ('o', '왜 그래? 뭐 찾아?', 'What’s wrong? Looking for something?'),
 ('me', 'Say you can’t find the car key.', '차 키가 안 보여.', 'I can’t find the car key.'),
 ('o', '또? 가방 안에 봤어?', 'Again? Did you look in your bag?'),
 ('me', 'Say you already looked, but it’s not there.', '벌써 봤는데 없어.', 'I already looked, but it’s not there.'),
 ('o', '어제 입은 바지 주머니는?', 'What about the pockets of the pants you wore yesterday?'),
 ('me', 'Say: oh, good idea — you’ll go check.', '아, 맞다. 가서 볼게.', 'Oh, right. I’ll go check.'),
 ('o', '찾았어?', 'Find it?'),
 ('me', 'Say you found it, and that she’s a genius.', '찾았다! 너 진짜 천재다.', 'Found it! You’re a genius.'),
 ('o', '알아. 다음부터는 문 옆에 놔둬.', 'I know. From now on, leave it by the door.'),
 ('me', 'Say okay, you will from now on.', '알겠어, 앞으로 그렇게 할게.', 'Okay, I’ll do that from now on.'),
])

scene('t05', 2, '존댓말', '식당 주문', 'Ordering at a restaurant', 'A server',
 'You and your wife sit down at a small neighborhood restaurant.', [
 ('o', '몇 분이세요?', 'How many people?'),
 ('me', 'Say two people.', '두 명이요.', 'Two.'),
 ('o', '이쪽으로 앉으세요. 메뉴판 여기 있어요.', 'Please sit over here. Here’s the menu.'),
 ('me', 'Ask what’s good here.', '여기 뭐가 맛있어요?', 'What’s good here?'),
 ('o', '된장찌개랑 제육볶음이 제일 잘 나가요.', 'The soybean stew and the spicy pork are the most popular.'),
 ('me', 'Order one of each.', '그럼 된장찌개 하나, 제육볶음 하나 주세요.', 'Then one soybean stew and one spicy pork, please.'),
 ('o', '제육은 좀 매운데 괜찮으세요?', 'The pork is a bit spicy — is that okay?'),
 ('me', 'Ask if they can make it less spicy.', '조금 덜 맵게 해 주실 수 있어요?', 'Could you make it a little less spicy?'),
 ('o', '네, 그렇게 해 드릴게요.', 'Sure, we’ll do that.'),
 ('o', '반찬 더 필요하시면 말씀하세요.', 'Let me know if you need more side dishes.'),
 ('me', 'Ask for a bit more kimchi.', '여기 김치 좀 더 주세요.', 'Could we get a little more kimchi?'),
 ('o', '네, 바로 갖다 드릴게요.', 'Sure, I’ll bring it right away.'),
 ('me', 'Later: ask for the check — say you’ll pay.', '계산할게요.', 'We’d like to pay.'),
 ('o', '이만 칠천 원입니다. 맛있게 드셨어요?', 'That’s 27,000 won. Did you enjoy it?'),
 ('me', 'Say it was really delicious.', '네, 정말 맛있었어요. 잘 먹었습니다.', 'Yes, it was really good. Thank you for the meal.'),
])

scene('t06', 2, '반말', '주말 계획', 'Weekend plans', 'Your wife',
 'Friday night. You’re both on the couch, deciding what to do this weekend.', [
 ('o', '내일 뭐 할까? 날씨 좋대.', 'What should we do tomorrow? They say the weather will be nice.'),
 ('me', 'Suggest going for a walk at the park.', '공원에 산책 갈까?', 'Want to go for a walk in the park?'),
 ('o', '좋아. 근데 아침에 너무 일찍은 싫어.', 'Sure. But I don’t want to go too early in the morning.'),
 ('me', 'Say then let’s go after lunch.', '그럼 점심 먹고 가자.', 'Then let’s go after lunch.'),
 ('o', '그래. 그리고 저녁에는 영화 보면 어때?', 'Okay. And how about a movie in the evening?'),
 ('me', 'Agree, and ask what she wants to watch.', '좋아. 뭐 보고 싶은데?', 'Sure. What do you want to see?'),
 ('o', '무서운 거 말고 웃긴 거.', 'Not something scary — something funny.'),
 ('me', 'Say okay, you’ll look for one tonight.', '알았어. 오늘 밤에 찾아볼게.', 'Okay. I’ll look for one tonight.'),
 ('o', '아, 일요일에는 엄마 집에 가야 돼.', 'Oh, on Sunday we have to go to my mom’s.'),
 ('me', 'Ask what time you should leave.', '몇 시에 출발해야 돼?', 'What time do we need to leave?'),
 ('o', '열한 시쯤? 길 막히니까.', 'Around eleven? Because of traffic.'),
 ('me', 'Say okay, then let’s sleep early on Saturday.', '알겠어. 그럼 토요일엔 일찍 자자.', 'Got it. Then let’s go to bed early Saturday.'),
])

scene('t07', 2, '존댓말', '처가 저녁 식사', 'Dinner at the in-laws’', 'Your mother-in-law, then father-in-law',
 'You arrive at your in-laws’ apartment for Sunday dinner.', [
 ('o', '어서 와. 오느라 고생했지?', 'Come in. Long trip, wasn’t it?'),
 ('me', 'Greet her and say you’re okay.', '안녕하세요, 어머님. 괜찮아요.', 'Hello, mother. I’m fine.'),
 ('o2', '왔어? 이리 와서 앉아.', 'You’re here? Come sit over here.'),
 ('me', 'Greet your father-in-law and ask how he’s been.', '아버님, 그동안 잘 지내셨어요?', 'Father, have you been well?'),
 ('o2', '나야 잘 지내지. 일은 요즘 어때?', 'Oh, I’m doing well. How’s work these days?'),
 ('me', 'Say it’s busy, but fun.', '좀 바쁜데 재미있어요.', 'It’s a bit busy, but fun.'),
 ('o', '자, 밥 먹자. 많이 먹어.', 'Okay, let’s eat. Eat a lot.'),
 ('me', 'Say the before-meal phrase.', '잘 먹겠습니다.', 'Thank you for the food.'),
 ('o', '잡채 먹어 봐. 내가 아침부터 만들었어.', 'Try the japchae. I made it this morning.'),
 ('me', 'Say it’s really delicious.', '와, 진짜 맛있어요.', 'Wow, this is really delicious.'),
 ('o', '더 줄까?', 'Want more?'),
 ('me', 'Say yes, just a little more please.', '네, 조금만 더 주세요.', 'Yes, just a little more, please.'),
 ('o2', '한국말이 많이 늘었네.', 'Your Korean has gotten a lot better.'),
 ('me', 'Thank him and say you’re still learning.', '감사합니다. 아직 열심히 배우고 있어요.', 'Thank you. I’m still working hard at it.'),
 ('o', '설거지는 하지 마. 그냥 앉아 있어.', 'Don’t do the dishes. Just sit.'),
 ('me', 'Insist politely that you’ll do it.', '아니에요, 제가 할게요.', 'No, no, I’ll do it.'),
])

scene('t08', 2, '존댓말', '택시', 'Taking a taxi', 'A taxi driver',
 'You get into a taxi in Seoul.', [
 ('o', '어디로 가세요?', 'Where to?'),
 ('me', 'Say Seoul Station, please.', '서울역으로 가 주세요.', 'To Seoul Station, please.'),
 ('o', '네. 기차 시간 급하세요?', 'Okay. Are you in a hurry for a train?'),
 ('me', 'Say your train is at three o’clock.', '세 시 기차예요.', 'My train is at three.'),
 ('o', '지금 길이 좀 막히는데, 시간은 될 거예요.', 'Traffic’s a bit heavy now, but you’ll make it.'),
 ('me', 'Ask about how long it will take.', '얼마나 걸려요?', 'About how long will it take?'),
 ('o', '한 이십 분? 한국 오신 지 오래되셨어요?', 'Maybe twenty minutes? Have you been in Korea long?'),
 ('me', 'Say your wife is Korean, so you come often.', '아내가 한국 사람이라서 자주 와요.', 'My wife is Korean, so I come often.'),
 ('o', '아, 그래서 한국말을 잘하시는구나.', 'Ah, that’s why your Korean is so good.'),
 ('me', 'Say: no, not yet — just a little.', '아니에요, 아직 조금밖에 못 해요.', 'Oh no, I only speak a little.'),
 ('o', '다 왔습니다. 만 이천 원 나왔어요.', 'Here we are. It came to 12,000 won.'),
 ('me', 'Ask if you can pay by card.', '카드 돼요?', 'Can I pay by card?'),
 ('o', '네, 여기 대 주세요.', 'Yes, tap it here.'),
 ('me', 'Thank him and tell him to have a good day.', '감사합니다. 좋은 하루 보내세요.', 'Thank you. Have a good day.'),
])

scene('t09', 2, '반말', '오늘 하루 어땠어?', 'How was your day?', 'Your wife',
 'Evening. Your wife comes home looking tired.', [
 ('o', '나 왔어… 오늘 진짜 힘들었어.', 'I’m home… Today was really rough.'),
 ('me', 'Say she worked hard today, and ask what happened.', '고생했어. 무슨 일 있었어?', 'You worked hard. What happened?'),
 ('o', '회의가 세 개나 있었는데 다 길어졌어.', 'I had three meetings, and they all ran long.'),
 ('me', 'Sympathize: that must have been tiring.', '아이고, 피곤했겠다.', 'Oh no, you must be exhausted.'),
 ('o', '응. 점심도 제대로 못 먹었어.', 'Yeah. I couldn’t even eat lunch properly.'),
 ('me', 'Offer to make her something to eat.', '내가 뭐 만들어 줄까?', 'Want me to make you something?'),
 ('o', '진짜? 라면 먹고 싶어.', 'Really? I want ramyeon.'),
 ('me', 'Say okay, and to go rest while you make it.', '알았어. 끓여 줄게, 가서 쉬어.', 'Okay. I’ll make it — go rest.'),
 ('o', '너는 오늘 어땠어?', 'How was your day?'),
 ('me', 'Say it was okay — nothing special.', '난 괜찮았어. 별일 없었어.', 'Mine was fine. Nothing special.'),
 ('o', '다행이다. 계란도 하나 넣어 줘.', 'Good. Put an egg in it too.'),
 ('me', 'Say of course.', '당연하지.', 'Of course.'),
])

scene('t10', 2, '존댓말', '약국에서', 'At the pharmacy', 'A pharmacist',
 'You have a sore throat and stop by a pharmacy.', [
 ('o', '어떻게 오셨어요?', 'How can I help you?'),
 ('me', 'Say your throat hurts.', '목이 아파요.', 'My throat hurts.'),
 ('o', '언제부터 아프셨어요?', 'Since when?'),
 ('me', 'Say since yesterday.', '어제부터요.', 'Since yesterday.'),
 ('o', '열도 있으세요?', 'Do you have a fever too?'),
 ('me', 'Say no fever, but you cough a little.', '열은 없는데 기침이 조금 나요.', 'No fever, but I have a bit of a cough.'),
 ('o', '그럼 이 약 드세요. 하루 세 번, 식후에 드시면 돼요.', 'Then take this. Three times a day, after meals.'),
 ('me', 'Ask if it makes you sleepy.', '먹으면 졸려요?', 'Does it make you sleepy?'),
 ('o', '조금 졸릴 수 있어요. 운전은 조심하세요.', 'It might make you a little drowsy. Be careful driving.'),
 ('me', 'Ask how much it is.', '얼마예요?', 'How much is it?'),
 ('o', '육천 원입니다. 물 많이 드시고 푹 쉬세요.', 'It’s 6,000 won. Drink lots of water and get some rest.'),
 ('me', 'Thank her.', '네, 감사합니다.', 'Okay, thank you.'),
])

scene('t11', 3, '반말', '집 보러 가는 날', 'Apartment viewing day', 'Your wife',
 'You and your wife just toured an apartment. You’re walking back to the car.', [
 ('o', '어땠어? 솔직하게 말해 봐.', 'What did you think? Be honest.'),
 ('me', 'Say the living room was bigger than you thought.', '거실이 생각보다 넓더라.', 'The living room was bigger than I expected.'),
 ('o', '맞아. 근데 부엌이 좀 어둡지 않았어?', 'Right. But wasn’t the kitchen kind of dark?'),
 ('me', 'Agree, and say there were few windows.', '응, 창문이 별로 없어서 그런 것 같아.', 'Yeah, I think it’s because there weren’t many windows.'),
 ('o', '회사까지는 얼마나 걸릴까?', 'How long would it take to get to work?'),
 ('me', 'Say it’s about thirty minutes by subway.', '지하철로 삼십 분쯤 걸릴 거야.', 'It’d be about thirty minutes by subway.'),
 ('o', '나쁘지 않네. 가격은 어떻게 생각해?', 'Not bad. What do you think about the price?'),
 ('me', 'Say it’s a bit expensive, but you like the location.', '좀 비싸긴 한데 위치는 마음에 들어.', 'It’s a bit pricey, but I like the location.'),
 ('o', '나도. 다른 데도 몇 군데 더 보고 결정할까?', 'Me too. Should we see a few more places before we decide?'),
 ('me', 'Agree — no need to rush.', '그래, 서두를 필요 없지.', 'Yeah, there’s no need to rush.'),
 ('o', '배고프다. 가는 길에 뭐 먹고 가자.', 'I’m hungry. Let’s eat something on the way.'),
 ('me', 'Suggest the noodle place you went to last time.', '지난번에 갔던 국숫집 갈까?', 'Want to go to that noodle place from last time?'),
])

scene('t12', 3, '존댓말', '설날 세배', 'New Year’s bow', 'Your father-in-law, then mother-in-law',
 'It’s 설날. The family has gathered, and it’s your turn to do the New Year’s bow.', [
 ('o', '자, 이제 세배하자.', 'Alright, time for the New Year’s bow.'),
 ('me', 'After bowing, wish them a happy New Year (the set phrase).', '새해 복 많이 받으세요.', 'Happy New Year — may you receive many blessings.'),
 ('o', '그래, 고맙다. 너희도 새해 복 많이 받아라.', 'Thank you. You two receive many blessings too.'),
 ('o', '올해는 건강하고 하는 일 다 잘되길 바란다.', 'This year, I hope you stay healthy and everything you do goes well.'),
 ('me', 'Thank him, and wish him good health this year.', '감사합니다. 아버님도 올해 건강하세요.', 'Thank you. Please stay healthy this year too, father.'),
 ('o2', '여기, 세뱃돈. 얼마 안 돼.', 'Here, New Year’s money. It’s not much.'),
 ('me', 'Politely say there’s no need — you’re an adult.', '아니에요, 어머님. 저는 괜찮아요.', 'Oh no, mother, I’m fine.'),
 ('o2', '그래도 받아. 이건 마음이야.', 'Take it anyway. It’s from the heart.'),
 ('me', 'Accept it with thanks, and say you’ll use it well.', '감사합니다. 잘 쓸게요.', 'Thank you. I’ll use it well.'),
 ('o', '떡국 먹었으니까 이제 한 살 더 먹었네.', 'You ate rice-cake soup, so now you’re a year older.'),
 ('me', 'Joke that you’d like to eat just one bowl, then.', '그럼 한 그릇만 먹을게요.', 'Then I’ll only have one bowl.'),
 ('o2', '하하, 많이 먹어도 돼.', 'Haha, you can eat as much as you like.'),
])

scene('t13', 3, '반말', '작은 다툼', 'A small disagreement', 'Your wife',
 'You forgot to do something you promised. Your wife isn’t thrilled.', [
 ('o', '오늘 택배 찾아온다며. 잊어버렸지?', 'You said you’d pick up the package today. You forgot, didn’t you?'),
 ('me', 'Admit it — say you totally forgot, sorry.', '아, 완전 깜빡했다. 미안해.', 'Ah, I totally forgot. Sorry.'),
 ('o', '내일 아침에 꼭 필요한 거였는데.', 'I really needed that tomorrow morning.'),
 ('me', 'Say you’ll go get it right now.', '지금 바로 가서 찾아올게.', 'I’ll go pick it up right now.'),
 ('o', '지금은 문 닫았을걸.', 'It’s probably closed now.'),
 ('me', 'Then say you’ll go first thing tomorrow morning.', '그럼 내일 아침 일찍 갔다 올게.', 'Then I’ll go first thing tomorrow morning.'),
 ('o', '몇 시에 여는지 알아?', 'Do you know what time it opens?'),
 ('me', 'Say you’re not sure, you’ll check.', '잘 모르겠어. 찾아볼게.', 'I’m not sure. I’ll look it up.'),
 ('o', '여덟 시래. 나 아홉 시에 나가야 돼.', 'It says eight. I have to leave at nine.'),
 ('me', 'Promise you’ll bring it before nine.', '아홉 시 전까지 꼭 갖다 줄게. 약속해.', 'I’ll get it to you before nine, I promise.'),
 ('o', '알았어. 다음엔 알람 맞춰 놔.', 'Okay. Next time, set an alarm.'),
 ('me', 'Say okay, and that you’re really sorry.', '응, 그럴게. 진짜 미안해.', 'Yeah, I will. I’m really sorry.'),
 ('o', '됐어. 대신 내일 커피 사 와.', 'It’s fine. But bring me a coffee tomorrow.'),
 ('me', 'Say: of course — her usual?', '당연하지. 늘 마시던 걸로?', 'Of course. Your usual?'),
])

scene('t14', 3, '존댓말', '이웃과 엘리베이터', 'A neighbor in the elevator', 'An older neighbor',
 'An older woman from your building steps into the elevator with you.', [
 ('o', '안녕하세요. 몇 층 가세요?', 'Hello. Which floor?'),
 ('me', 'Say the 12th floor, and thank her.', '십이 층이요. 감사합니다.', 'Twelfth, thanks.'),
 ('o', '새로 이사 오셨나 봐요. 처음 뵙는 것 같아요.', 'You must have just moved in. I don’t think we’ve met.'),
 ('me', 'Say yes, you moved in last month.', '네, 지난달에 이사 왔어요.', 'Yes, we moved in last month.'),
 ('o', '어머, 한국말 잘하시네요. 어디서 오셨어요?', 'Oh my, your Korean is good. Where are you from?'),
 ('me', 'Say you’re from America.', '미국에서 왔어요.', 'I’m from the US.'),
 ('o', '여기 살기 괜찮아요? 불편한 건 없어요?', 'Is it nice living here? Anything inconvenient?'),
 ('me', 'Say it’s quiet and nice, and you like it.', '조용하고 좋아요. 마음에 들어요.', 'It’s quiet and nice. I like it.'),
 ('o', '분리수거는 목요일 저녁에 하는 거 아시죠?', 'You know recycling is on Thursday evenings, right?'),
 ('me', 'Say you didn’t know — thanks for telling you.', '몰랐어요. 알려 주셔서 감사합니다.', 'I didn’t know. Thanks for letting me know.'),
 ('o', '저는 여기서 내려요. 좋은 하루 보내세요.', 'This is my stop. Have a nice day.'),
 ('me', 'Say goodbye politely and wish her a good day too.', '안녕히 가세요. 좋은 하루 보내세요.', 'Goodbye. Have a nice day too.'),
])

scene('t15', 3, '반말', '여행 계획', 'Planning a trip', 'Your wife',
 'You’re both looking at flights on a laptop.', [
 ('o', '봄에 어디 가고 싶어? 제주도 어때?', 'Where do you want to go in spring? How about Jeju?'),
 ('me', 'Say you went last year — how about somewhere new?', '작년에 갔잖아. 새로운 데 어때?', 'We went last year. How about somewhere new?'),
 ('o', '그럼 부산? 바다도 보고 회도 먹고.', 'Then Busan? See the ocean, eat raw fish.'),
 ('me', 'Say good — you’ve wanted to try the pork soup there.', '좋다. 돼지국밥 먹어 보고 싶었어.', 'Sounds good. I’ve wanted to try dwaeji-gukbap.'),
 ('o', 'KTX 타면 두 시간 반이면 가.', 'By KTX it only takes two and a half hours.'),
 ('me', 'Ask how many nights you should stay.', '몇 박 할까?', 'How many nights should we stay?'),
 ('o', '이박 삼일이면 충분하지 않을까?', 'Wouldn’t two nights, three days be enough?'),
 ('me', 'Suggest a hotel with an ocean view.', '바다 보이는 호텔로 하자.', 'Let’s get a hotel with an ocean view.'),
 ('o', '그건 비싸. 대신 맛있는 거 많이 먹자.', 'That’s expensive. Let’s eat lots of good food instead.'),
 ('me', 'Say that’s a better idea.', '그게 더 좋은 생각이다.', 'That’s a better idea.'),
 ('o', '그럼 표는 네가 예약해.', 'Then you book the tickets.'),
 ('me', 'Say okay, you’ll do it tonight.', '알았어. 오늘 밤에 할게.', 'Okay. I’ll do it tonight.'),
])

scene('t16', 3, '존댓말', '병원 예약 전화', 'Booking a clinic appointment', 'A receptionist',
 'You call a dental clinic to make an appointment.', [
 ('o', '네, 미소치과입니다.', 'Hello, Miso Dental.'),
 ('me', 'Say you’d like to make an appointment.', '예약하고 싶은데요.', 'I’d like to make an appointment.'),
 ('o', '처음 오시는 거예요?', 'Is this your first visit?'),
 ('me', 'Say yes, it’s your first time.', '네, 처음이에요.', 'Yes, it’s my first time.'),
 ('o', '어디가 불편하세요?', 'What seems to be the problem?'),
 ('me', 'Say a tooth hurts when you eat cold things.', '찬 거 먹으면 이가 아파요.', 'My tooth hurts when I eat cold things.'),
 ('o', '언제가 편하세요?', 'When works for you?'),
 ('me', 'Ask if Wednesday afternoon is possible.', '수요일 오후에 가능해요?', 'Is Wednesday afternoon possible?'),
 ('o', '수요일은 네 시 반만 비어 있어요.', 'On Wednesday, only four-thirty is open.'),
 ('me', 'Say four-thirty is fine.', '네 시 반 괜찮아요.', 'Four-thirty is fine.'),
 ('o', '성함이랑 연락처 알려 주시겠어요?', 'Could I have your name and phone number?'),
 ('me', 'Say your name is Tyler, and you’ll text the number.', '타일러예요. 번호는 문자로 보내 드릴게요.', 'It’s Tyler. I’ll text you my number.'),
 ('o', '네, 그럼 수요일에 뵙겠습니다.', 'Okay, see you on Wednesday.'),
 ('me', 'Thank her and say goodbye.', '감사합니다. 수고하세요.', 'Thank you. Take care.'),
])

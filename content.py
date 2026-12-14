from build import viewer, shot, video

# Presentation page

PRES = dict(
    file='presentation.html', title='AI presentations with Gamma', tool='Gamma', accent='red',
    search='A student portfolio page about making a pitch deck with AI presentation tools. It shows the final Gamma deck in a slide viewer, screenshots of the process, pros and cons, a comparison with Slidesgo, Canva and SlidesAI where each deck can be paged through, and a reflection on AI presentation makers in education. Black and white layout with a red accent.',
    kicker_icon='monitor', kicker='Presentation',
    h1='My Gamma presentation',
    intro=[
        'For this task I made a pitch deck for a project idea called Korean Learning Hub. It is a platform that helps Indonesian students learn Korean through web lessons and 1-on-1 tutoring before they study in Korea.',
        'I made the same deck with four AI tools. I chose the Gamma version as my main work. The decks from Slidesgo, Canva and SlidesAI are further down the page.',
    ],
    facts=[('star', 'Main tool: Gamma (gamma.app)'), ('list', '10 slides, free plan'), ('target', 'Audience: partner schools')],
    hero=viewer('gamma', 10, 'Gamma', thumbs=True),
    brief=dict(title='My prompt',
               quote='Make a pitch deck for a Korean learning hub for Indonesian students, with a web-based program and a 1-on-1 program. Make it colourful and use a different colour for each slide. Keep the sentences short so they are easy to read. Use 10 to 14 slides, starting with the introduction, then data, market, programs and features.',
               note='This is a cleaner version of what I typed in Gamma. The original is in the top left of Figure 3. I used the same idea for the other three tools.'),
    process=dict(
        lede='Gamma has an agent that works through chat. It asked me a few things before it made the slides.',
        figs=[
            ('shot3.jpg', 908, 'Gamma agent chat with a setup form asking who the deck is for and which language to use', 'chat', 'Setup questions',
             'The agent repeated my request and then asked two questions: who the deck is for, and which language to use. I chose partner schools and English with some Indonesian terms. These answers changed the tone of the whole deck.'),
            ('shot1.jpg', 908, 'Gamma searching the web and listing sources about Korean learning demand in Indonesia', 'search', 'Web search',
             'Gamma searched the web for data about Korean learners in Indonesia and showed the sources it used. It also told me that 212 million internet users is a different number from the number of people learning Korean.'),
            ('shot2.jpg', 908, 'Gamma review screen with an editable slide outline', 'list', 'Outline review',
             'Before the design step, Gamma showed me the full outline. I could move slides around and edit the points. Changing the outline here was faster than changing the finished slides later.'),
            ('shot4.jpg', 908, 'Gamma editor with the Styles panel open', 'sliders', 'Editing',
             'The Styles panel changes the fonts, colours, logo and chart style for the whole deck at once. There are also buttons like "Make it more visual" and "Shorten text" for one slide.'),
        ]),
    pros=dict(
        lede='These points come from making and editing the deck several times.',
        pros=[
            ('target', 'Right audience', 'Because of the setup questions, the deck is written for schools from the first slide ("For partner schools and institutions"). The Slidesgo deck turned my idea into a request for sponsor money.'),
            ('shield', 'No made-up numbers', 'When Gamma could not find a reliable number, it wrote a note like "Learner count, figure and source to be added". At first this annoyed me. After I saw the fake numbers in the Slidesgo deck, I liked it more.'),
            ('palette', 'Follows the design brief', 'Each slide has its own colour, the sentences are short, and the pictures fit the topic. For example, the demand slide has Korean food and the web program slide has a student with a laptop.'),
            ('chart', 'Diagrams', 'On the market slide Gamma turned my list of learner groups into a diagram. I did not ask for it, but it is easier to understand than a bullet list.'),
            ('sliders', 'Easy to customise', 'Fonts, colours, layout and single slides can be changed in a few clicks. It is easy for a beginner like me.'),
        ],
        cons=[
            ('lock', 'Free plan limit of 10 slides', 'Gamma planned 13 slides and then cut the deck to 10. The pricing, roadmap and closing slides were removed, so the deck ends on "How it works" with no request to the school. I would need to add the last slide myself.'),
            ('gap', 'Missing data', 'The learner count and market size are still empty. I need to find these numbers and check the sources before I can present the deck.'),
            ('image', 'AI photos of people', 'The image setting was "AI images", so the students and the tutor in the photos are not real people. For a real meeting with a school I would change them to real photos.'),
            ('tag', 'Gamma badge', 'On the free plan, each slide has a small "Made with Gamma" badge.'),
        ]),
    compare=dict(
        lede='I also made the deck in Slidesgo, Canva and SlidesAI. You can click through each deck below.',
        head=[('clock', 'Ease of use'), ('palette', 'Design'), ('chart', 'Content and data'), ('target', 'Good for')],
        rows=[
            ['Gamma', 'Chat, setup form, outline I can edit', 'Bold, one colour per slide, matching pictures', 'Web search with sources, gaps left open', 'A deck to present'],
            ['Slidesgo', 'Simple, few steps', 'One soft template, small text', 'Long, with some made-up numbers', 'A long first draft'],
            ['Canva', 'Slow to generate', 'Clean and colourful, almost no pictures', 'Statistics with a source line', 'Slides with data'],
            ['SlidesAI', 'Many confirm steps', 'Yellow theme, small typewriter font', 'Notes on competitors, prices and risks', 'Research notes'],
        ],
        tools=[
            dict(name='Slidesgo', media=viewer('slidesgo', 12, 'Slidesgo'),
                 rows=[('sliders', 'Features', 'Makes a full deck from a template. It has buttons to make the text shorter or longer.'),
                       ('clock', 'Usability', 'The interface is the simplest of the four. Changing the design took a long time because I had to edit each element one by one.'),
                       ('chart', 'Outcome', 'It made 12 slides, the longest deck. The "Pilot Traction" slide says 120 students enrolled, 85% completion and an NPS of 62, but there was no pilot. The last slide still has template text (youremail@freepik.com), and the writing sounds like AI.')],
                 verdict='I would use Slidesgo for a quick first draft with many slides, and then check each number.'),
            dict(name='Canva', media=viewer('canva', 13, 'Canva'),
                 rows=[('sliders', 'Features', 'The deck opens in the normal Canva editor, so all the usual Canva tools are there.'),
                       ('clock', 'Usability', 'It took longer to generate than the other tools. Editing was easy for me because I have used Canva before.'),
                       ('chart', 'Outcome', 'It made 13 clean slides with big numbers, for example 86.5% of surveyed Indonesians like Korean culture and about 16% pass EPS-TOPIK. Most of these numbers have a source line. The deck has almost no pictures, so it looks a bit flat.')],
                 verdict='Canva had the best content. A mix of the Gamma design and the Canva data would make a good deck.'),
            dict(name='SlidesAI', media=viewer('slidesai', 10, 'SlidesAI'),
                 rows=[('sliders', 'Features', 'It builds the deck in small stages and asks you to confirm each one.'),
                       ('clock', 'Usability', 'I had to press confirm many times, so it took a long time to get the final deck.'),
                       ('chart', 'Outcome', 'The research is good. It compares competitors like TTMIK, EduPoint and italki with their prices and has a slide about risks. However, it used yellow for all slides, and the small typewriter font is hard to read from far away.')],
                 verdict='The research in SlidesAI is useful, but I would need to redesign the slides before presenting.'),
        ],
        why=['Each tool had a strong point. Slidesgo was fast, Canva had the best numbers and SlidesAI had the most research. Gamma asked who the deck was for, followed my design brief and let me edit the outline first.',
             'The data was the main reason for my choice. Gamma left a note when it could not find a number. Slidesgo wrote numbers that are not true, and an audience would believe them.']),
    edu=dict(
        title='Gamma in education', lede='Gamma can help teachers make slides faster. The way it works can also help students learn how to plan a presentation.',
        uses=[('board', 'Teachers', 'A Korean teacher in Indonesia could turn a lesson plan into a deck in a few minutes and use the extra time for speaking practice. Gamma asks about audience and language, so she could also make an English version or an easier version for beginners.'),
              ('student', 'Students', 'A teacher could ask students to write their own outline first, then compare it with the outline from Gamma, and only then make the slides. This way students practise planning the story before choosing colours.'),
              ('book', 'Research skills', 'Gamma shows its sources and leaves notes where data is missing. A teacher could give these missing parts as homework, for example finding the number of Korean learners in Indonesia and where that number comes from.')],
        limits=[('scale', 'Ethical', 'AI images can show people who do not exist, and some tools make up statistics. Students might copy these into their work without checking. It is also hard for a teacher to know how much of a fast AI deck is the student\'s own work.'),
                ('wallet', 'Practical', 'The free plan cut my deck from 13 to 10 slides and removed the ending. For regular use, a school would need to pay. Gamma also needs a stable internet connection, which some schools in Indonesia do not have.'),
                ('monitor', 'Technical', 'Gamma makes slides as web cards, so the deck may need fixing after export to PowerPoint or Google Slides. The AI also does not know the class, for example which topic students found difficult last week.')]),
    reflection=[
        'Before this task I mostly judged AI presentation tools by how good the slides looked. After making the same deck four times, I pay more attention to what a tool does when it cannot find information. Slidesgo made up numbers, Canva used data with sources, and Gamma left the gaps for me to fill.',
        'The part of Gamma I liked most was the questions. It asked me about the audience, the language and the outline. Answering them helped me think about my own project. I think this is useful in education, because students also have to think when the tool asks them questions.',
        'For my next presentation I plan to use Gamma for the structure and design, check the facts with sources, and write the final story myself.',
    ],
)

# Images page

IMG = dict(
    file='images.html', title='AI images with Kittl', tool='Kittl', hero_ratio='1fr', accent='orange',
    search='A student portfolio page about making a book cover mockup with AI image tools. It shows the final Kittl cover, screenshots of the Kittl Creative Agent, pros and cons, the same book from Leonardo, Dreamina and Pixlr side by side, and a reflection on AI images in education. Black and white layout with a red accent.',
    kicker_icon='image', kicker='Images',
    h1='My Kittl book cover',
    intro=[
        'For the image task I made a book mockup for the same project, Korean Learning Hub. I asked four AI image tools to make the cover and compared the results.',
        'I chose the cover from Kittl. The title is spelled correctly and the design is simple and modern. The process and the other results are below.',
    ],
    facts=[('star', 'Main tool: Kittl (kittl.com), Creative Agent'), ('grid', '4 cover options'), ('target', 'For self-study learners of Hangul')],
    hero='<figure class="cover"><img src="img/img-kittl.jpg" alt="Kittl result, a blue hardcover book titled Korean Learning Hub with orange, yellow and blue shapes, standing on a blue block" width="832" height="1248" fetchpriority="high"></figure>',
    brief=dict(title='My prompt', quote='Create a mockup book for a learning platform called Korean Learning Hub.',
               note='All four tools started with this prompt. In Kittl I added more details by answering its questions (Figure 1). Later I asked for a subtitle, because the book is for Indonesian students who want to study in Korea (Figure 3).'),
    process=dict(
        lede='I used the Kittl Creative Agent, which works through chat. Like Gamma, it asked me some questions first.',
        figs=[
            ('kshot1.jpg', 867, 'Kittl Creative Agent asking four questions about the book', 'chat', 'Four questions',
             'Kittl asked what the book teaches, who it is for, what style I wanted and how many options to make. I chose Hangul basics, self-study learners, clean and modern, and four options. Clicking answers was easier than writing a long prompt.'),
            ('kshot2.jpg', 867, 'Four book mockups from Kittl in different styles', 'grid', 'Four options',
             'Kittl made four different covers. It recommended the ivory and coral one, but I chose the blue, orange and yellow cover because it looks friendly and is easy to see on a screen.'),
            ('kshot3.jpg', 908, 'Kittl chat where the update costs 20 tokens and only 18 are left', 'coin', 'Not enough tokens',
             'I asked Kittl to add a subtitle for Indonesian students. It suggested "Korean for Indonesian Students Studying in Korea" and asked which cover to update. The change needed 20 tokens and I had 18, so my final cover has no subtitle.'),
            ('kshot4.jpg', 867, 'Kittl Discover page with mockups and templates', 'layout', 'Templates and mockups',
             'Kittl also has a large library of templates, mockups and styles. It works like a design tool with AI inside it, so I could keep editing the result.'),
        ]),
    pros=dict(
        lede='These points come from my time with the Creative Agent, from the first question until my tokens ran out.',
        pros=[
            ('type', 'Correct text', 'All four covers say "Korean Learning Hub" with no spelling mistakes. Pixlr and Dreamina did not get the title right, so this was important for me.'),
            ('chat', 'Help with the prompt', 'The four questions turned my one-line prompt into a clear design brief. I did not need to know design words to get a good result.'),
            ('grid', 'Several options', 'Kittl gave me four different styles at once. Comparing them helped me decide what I liked.'),
            ('palette', 'Clean mockups', 'The books stand on simple blocks with soft light, like a product photo. The designs are not crowded.'),
            ('layout', 'Extra design tools', 'Templates, mockups and social media layouts are in the same app, so I could use the cover later for a poster or a post.'),
        ],
        cons=[
            ('coin', 'Tokens run out fast', 'One small edit cost 20 tokens and I had 18 left. Because of this I could not add the subtitle, which was the most important part for Indonesian students.'),
            ('eye', 'Shapes that look like Hangul', 'The orange and blue shapes on my cover look like Korean letters, but I do not think they spell a real word. In a book about Hangul, beginners might think they are real letters.'),
            ('target', 'Audience not shown', 'Without the subtitle, the cover does not show that the book is for Indonesian students.'),
            ('tag', 'Upgrade offers', 'A sale banner with a countdown stayed at the top of the screen, and the token message appeared in the middle of the chat.'),
        ]),
    compare=dict(
        lede='I asked Leonardo, Dreamina and Pixlr for the same book. Here are the four results.',
        lineup='''<div class="lineup">
<figure class="win"><div class="frame"><img src="img/img-kittl.jpg" alt="Kittl cover" width="832" height="1248" loading="lazy"></div><figcaption><b>Kittl</b><span>my choice</span></figcaption></figure>
<figure><div class="frame"><img src="img/img-leonardo.jpg" alt="Leonardo cover with many details" width="1024" height="1024" loading="lazy"></div><figcaption><b>Leonardo</b><span>GPT image model</span></figcaption></figure>
<figure><div class="frame"><img src="img/img-dreamina.jpg" alt="Dreamina cover titled Korea Classroom" width="1200" height="1200" loading="lazy"></div><figcaption><b>Dreamina</b><span>wrong title</span></figcaption></figure>
<figure><div class="frame"><img src="img/img-pixlr.jpg" alt="Pixlr cover with the misspelled title Korpea Learmimg Hup" width="1024" height="1024" loading="lazy"></div><figcaption><b>Pixlr</b><span>broken text</span></figcaption></figure>
</div>''',
        head=[('type', 'Text on the cover'), ('target', 'Follows the prompt'), ('palette', 'Look'), ('star', 'Good for')],
        rows=[
            ['Kittl', 'Correct title, no subtitle', 'Yes, after the questions', 'Clean and modern', 'Covers and posters with text'],
            ['Leonardo', 'Mostly correct, small stamp text broken', 'Yes, with many extras', 'Very full, looks like AI', 'Ideas and mood'],
            ['Dreamina', 'Clear, but the wrong title', 'No, the name changed', 'Polished, Namsan Tower drawn twice', 'Scenes without text'],
            ['Pixlr', 'Misspelled', 'Partly', 'Plain textbook style', 'Simple background pictures'],
        ],
        tools=[
            dict(name='Leonardo', media='<img src="img/img-leonardo.jpg" alt="Leonardo cover" width="1024" height="1024" loading="lazy">',
                 rows=[('sliders', 'Features', 'Leonardo lets you choose the model. I used a GPT image model, which is good at writing text in images.'),
                       ('clock', 'Usability', 'Simple. You type a prompt and wait. Since it is the same model ChatGPT uses, ChatGPT would probably give a similar picture.'),
                       ('image', 'Outcome', 'It added the most details: the title, an Indonesian subtitle, a Korean line (한국 유학의 시작은 여기서), a checklist and a girl looking at Seoul. The small text on the round stamp is broken. With cherry blossoms, a palace, a tower and stamps on one cover, it looks crowded.')],
                 verdict='Leonardo understood my idea best. I would use it for ideas and then remove many of the details.'),
            dict(name='Dreamina', media='<img src="img/img-dreamina.jpg" alt="Dreamina cover" width="1200" height="1200" loading="lazy">',
                 rows=[('sliders', 'Features', 'It has several image models, but most of them need a paid plan.'),
                       ('clock', 'Usability', 'Easy to start. The free plan has only a few models, so I could not try the better ones.'),
                       ('image', 'Outcome', 'The cover looks professional and the Indonesian subtitle is correct. But the big title says "Korea Classroom" and the spine says "Korea Beyond Classroom", so it did not follow my prompt. It also drew Namsan Tower twice and added an "AI" mark and a watermark.')],
                 verdict='Dreamina looks good, but I cannot use a cover with the wrong name.'),
            dict(name='Pixlr', media='<img src="img/img-pixlr.jpg" alt="Pixlr cover" width="1024" height="1024" loading="lazy">',
                 rows=[('sliders', 'Features', 'A free image generator inside an online photo editor.'),
                       ('clock', 'Usability', 'The fastest and simplest of the four tools.'),
                       ('image', 'Outcome', 'The title says "Korpea Learmimg Hup" and the small labels are random letters. The layout is a common blue textbook style with icons that have no meaning.')],
                 verdict='Pixlr is fine for a quick background picture, but not for anything with words.'),
        ],
        why=['Leonardo had the most details and Dreamina looked the most professional. Kittl was the only one that gave me a clean cover with the right title, so I did not need to fix it before showing it to someone. The questions also helped me decide who the book is for before it made the design.',
             'Text was the biggest problem in this task. Two of the four tools could not write the three words of the title. For things people need to read, like a book cover, a poster or a worksheet, correct text is the first thing I check.']),
    edu=dict(
        title='AI images in education', lede='Teachers make a lot of visual material, and most of them are not designers. Kittl can help with that.',
        uses=[('board', 'Teachers', 'A teacher can make a cover for a worksheet, a poster for a class event or flashcards in a few minutes. Kittl gives four options, so the teacher could also let the class vote for one.'),
              ('student', 'Students', 'The Kittl questions are like a design brief. Students could answer the same questions on paper first (audience, purpose, style) and then compare their answers with the AI result. This helps them practise planning.'),
              ('eye', 'Checking images', 'Putting the four covers side by side, like on this page, is a good class activity. Students can look for the misspelled title, the wrong name and the tower drawn twice, and learn to check AI pictures more carefully.')],
        limits=[('scale', 'Ethical', 'AI images can show a culture in the wrong way, like fake Hangul or a landmark drawn twice. In a language class this is a problem, because beginners believe what they see. It is also not clear who owns AI images, so schools should be careful about printing and selling them.'),
                ('wallet', 'Practical', 'All the tools I tried limit free use with tokens, credits or paid models. My subtitle failed because I was 2 tokens short. A class of 30 students would reach these limits quickly unless the school pays.'),
                ('type', 'Technical', 'Text inside AI images is still not reliable. Pixlr misspelled the title, Dreamina changed it, and Leonardo broke the small text. For learning materials, it is safer to make the picture with AI and add the text in an editor.')]),
    reflection=[
        'I thought the image task would be the easiest, because you only type a prompt and get a picture. The hardest part was the text. All tools made a nice-looking book, but two of them could not write the name correctly. Now I check the text in an AI image first.',
        'I also noticed a similar pattern to my presentation task. Gamma and Kittl, the two tools I chose, both asked me questions before making anything. The tools that did not ask had to guess, and they made more mistakes. Asking "who is this for?" is a good habit for students too.',
        'My cover is not finished yet. It still needs the subtitle for Indonesian students, and I would add it myself as normal text. In the future I plan to use AI for the picture and write the text myself.',
    ],
)

# Video page

VID = dict(
    file='video.html', title='AI video with HeyGen', tool='HeyGen', hero_ratio='1.7fr', accent='green',
    search='A student portfolio page about making a promo video with AI video tools. It plays the final HeyGen video, shows screenshots of the HeyGen Video Agent, pros and cons, and the AI Studios and PixVerse videos plus a Runway paywall for comparison, with a reflection on AI video in education. Black and white layout with a red accent.',
    kicker_icon='play', kicker='Video',
    h1='My HeyGen promo video',
    intro=[
        'For the video task I made a short promotional video for Korean Learning Hub. I tried four AI video tools, and three of them made a finished video.',
        'I chose the HeyGen video. It is 40 seconds long, explains Hangeul well, and the voice sounds the most natural.',
    ],
    facts=[('star', 'Main tool: HeyGen (heygen.com), Video Agent'), ('clock', '40 seconds, 5 scenes, landscape'), ('type', 'English voice with captions')],
    hero=video('heygen.mp4', 'v-heygen.jpg', 1280, 720),
    brief=dict(title='My prompt',
               quote='Create a promotional video for a platform called Korean Learning Hub. It is a platform for students from Indonesia to learn Hangeul for study abroad in Korea.',
               note='This is a cleaner version of what I typed in HeyGen (Figure 1). I used the same prompt in AI Studios, PixVerse and Runway.'),
    process=dict(
        lede='The HeyGen Video Agent planned the video with me step by step. I could check the script before using my one free video.',
        figs=[
            ('vshot1.jpg', 908, 'HeyGen start screen with inspiration cards', 'layout', 'Inspiration',
             'The start screen shows example styles such as brand intros, captions and formats. A note under the prompt box says free videos can be up to 60 seconds.'),
            ('vshot2.jpg', 908, 'HeyGen plan and review screen with avatar, voice, length and a five scene script', 'list', 'Review before generating',
             'The agent made a plan, chose music and captions, and showed everything on one screen. I could read the five-scene script and check the avatar, voice, length and language before I pressed Generate.'),
            ('vshot4.jpg', 908, 'HeyGen finished video with a note about a changed label and a feedback box', 'shield', 'A change to the script',
             'After the video was finished, the agent explained one change. It replaced the label "Fast to Master" with "Start Here", because the video could not prove how fast students learn. Then it asked for feedback.'),
            ('vshot3.jpg', 908, 'HeyGen ready to post window with YouTube, Instagram and LinkedIn', 'share', 'Ready to post',
             'HeyGen can post the video to YouTube, Instagram or LinkedIn and writes the title for you. This would be useful for a real promotion.'),
        ]),
    pros=dict(
        lede='I watched the video many times and compared it with the plan HeyGen showed me.',
        pros=[
            ('mic', 'Natural voice', 'The voice sounds close to a real person and has normal pauses. The PixVerse voice sounded robotic compared to it.'),
            ('book', 'Correct content', 'The video says Hangeul has 24 basic letters (14 consonants and 10 vowels) and shows all of them with their sounds. This is a good way to show what the platform teaches.'),
            ('list', 'Review screen', 'The script, avatar, voice, captions and length were all on one screen before generating. With only one free video, this was important.'),
            ('shield', 'Careful claims', 'The agent changed "Fast to Master" to "Start Here" by itself. Gamma did something similar in my presentation task.'),
            ('play', 'Real footage', 'The Gangnam subway exit and the campus shots look like real places. They are mixed with simple graphics like the alphabet grid and a campus checklist.'),
        ],
        cons=[
            ('user', 'Presenter does not match the audience', 'The avatar is "Brianna", a Western-looking woman. The video is for Indonesian students going to Korea, so an Indonesian or Korean presenter would feel more personal. I left the avatar on Auto, so I did not choose her.'),
            ('lock', 'One free video', 'The review screen said I had 1 free video. A second version with another avatar would cost money.'),
            ('tag', 'Watermark', 'There is a HeyGen logo in the corner of every scene on the free plan.'),
            ('eye', 'Hard-to-read scene', 'The scene that introduces the Korean alphabet starts almost empty, with light grey text on a white background.'),
        ]),
    compare=dict(
        lede='I gave the same prompt to AI Studios, PixVerse and Runway. You can play the other two videos below.',
        head=[('clock', 'Free result'), ('mic', 'Voice and look'), ('book', 'Content'), ('sliders', 'Control')],
        rows=[
            ['HeyGen', '40 s, landscape', 'Natural voice, presenter and real footage', 'Correct Hangeul facts', 'Review screen and feedback in chat'],
            ['AI Studios', '30 s, vertical', 'Cinematic AI images, word-by-word captions', 'One scene shows an English grammar lesson', 'Many questions, scene outline'],
            ['PixVerse', '5 s', 'Looks and sounds like AI', 'Typo in the end card', 'Very little'],
            ['Runway', 'No video on the free plan', ('The video model needed an upgrade, so I only saw the plan', 3)],
        ],
        tools=[
            dict(name='AI Studios', tall=True, media=video('aistudios.mp4', 'v-aistudios.jpg', 720, 1280),
                 rows=[('sliders', 'Features', 'An agent asks about the video type, layout and style. Then it writes an outline with scene titles, script, visual direction and music, and you can edit each scene.'),
                       ('clock', 'Usability', 'The questions helped the video match what I wanted, and the outline was easy to change. Exporting the video took a long time.'),
                       ('play', 'Outcome', 'A 30-second vertical video with warm images of students in Seoul, good for Instagram or TikTok. In one scene, the tablet shows a lesson called "Negative Sentences" in English. For a Hangeul platform this is a big mistake.')],
                 extra=shot('vaist.jpg', 'AI Studios outline with key messages and scene details', cap='AI Studios made an 8-scene outline before making the video.').replace('<figure class="">', '<figure style="margin-top:20px">'),
                 verdict='AI Studios had the best planning screen and the nicest images. I would use it for social media videos after checking each scene.'),
            dict(name='PixVerse', media=video('pixverse.mp4', 'v-pixverse.jpg', 1280, 720),
                 rows=[('sliders', 'Features', 'Text or image to video with the V6 model.'),
                       ('clock', 'Usability', 'Fast to start, but the free plan only makes clips of about 5 seconds, so I could not try much.'),
                       ('play', 'Outcome', 'A 5-second clip of a student writing at a desk, then an end card. The video and voice look and sound like AI. The end card says "Pepare for Your Study Abroad Journey", so "Prepare" is misspelled, and the app on the laptop is made up.')],
                 verdict='PixVerse is too short for a promo video. It could be used for one short background shot.'),
            dict(name='Runway', media=shot('vrunway.jpg', 'Runway chat saying video generation is not available on the current plan', cap='Runway asked me to upgrade before making a video.'),
                 rows=[('sliders', 'Features', 'An agent that plans a 15-second promo with several shots. It can also make still images or a storyboard.'),
                       ('lock', 'Usability', 'The chat understood my prompt, but video generation was not available on the free plan, even with 494 credits in my account.'),
                       ('play', 'Outcome', 'No video. It offered to make key art or a storyboard.')],
                 verdict='I could not test the video quality. For students without a budget, Runway was not usable.'),
        ],
        why=['AI Studios had nicer pictures and a better planning screen. I still chose HeyGen because the content is right. All scenes are about Hangeul or life in Korea, the alphabet facts are correct, and the voice is pleasant to listen to.',
             'For a school promo, one wrong scene can make people trust the school less. A parent who sees an English grammar lesson in a Korean course video would be confused.']),
    edu=dict(
        title='AI video in education', lede='Video takes the longest to make by hand, so AI can save teachers a lot of time here. Mistakes are also harder to notice in a video.',
        uses=[('board', 'Teachers', 'A teacher could turn one lesson, like the 24 Hangeul letters, into a short video for students to watch at home. Then class time can be used for speaking practice. HeyGen has a language setting, so a Korean teacher in Indonesia could make a version in Bahasa Indonesia.'),
              ('student', 'Students', 'Students who are shy on camera can write their own script and let an avatar read it. The review screen also shows them how to plan a video scene by scene.'),
              ('eye', 'Media literacy', 'Students can watch the AI Studios and PixVerse videos and look for the English grammar slide, the typo and the fake app. This helps them think more carefully about videos on social media.')],
        limits=[('scale', 'Ethical', 'An avatar looks like a real teacher, but it is not a real person. Viewers should know the presenter is AI. Avatars can also copy real faces and voices, so schools need clear rules about this.'),
                ('wallet', 'Practical', 'Free plans were the biggest problem in this task. HeyGen gave one video, PixVerse gave 5 seconds and Runway gave nothing. Video tools cost more than slide or image tools, so a school would need a budget.'),
                ('monitor', 'Technical', 'Videos take a long time to export and the files are big. A mistake in one scene is easy to miss, so a teacher has to watch the whole video before showing it to the class.')]),
    reflection=[
        'Money mattered most in the video task. With slides and images I could try most features for free. With video, one tool gave me nothing and another gave me only five seconds. Students and teachers with no budget can only see a small part of what these tools do.',
        'I also had to watch more carefully. The first time, I thought the AI Studios video was the best because the images are beautiful. The second time, I noticed the English grammar slide. In a video, the pictures keep moving, so mistakes are easier to miss.',
        'After three tasks, I see that the tools I chose have something in common. Gamma left gaps when it had no data, Kittl asked who the book was for, and HeyGen removed a claim it could not prove. When I choose an AI tool now, I check if it is honest about what it knows.',
    ],
)

# Chatbot page

REPLIKA_CAPS = ['Profile: relationship role, backstory and voice style', 'Diary: Bob writes about our first chat', 'Adding a memory by hand',
                'New memories that Bob saved from our chat', 'My conversation with Bob about Korean Learning Hub', 'Walking around the 3D room']
DID_CAPS = ['Creating an avatar from a photo or a video', 'Voice settings: Indonesian is in the language list', 'Voice library: premium voices need the Pro plan',
            'Behaviour: role, personality and agent prompt', 'Knowledge settings and creativity level', 'Adding media and a slide deck for the agent to present',
            'Greeting, conversation starters and camera settings', 'Topics to avoid, response length and memory settings']
CHATLING_CAPS = ['Setup: I picked the Education Admissions use case', 'Fine-tune: AI model and instructions', 'Widget design for my bot Guru Korea',
                 'Dashboard: some parts are empty on the free plan', 'Analytics: most charts say Upgrade to view', 'Workflow templates',
                 'Sync contacts to a CRM workflow', 'Playground: testing Guru Korea in Indonesian', 'Conversation log of my test', 'Human handoff settings']
SOUL_CAPS = ['Agent templates, mostly for healthcare and business', 'Role, purpose, greeting and objectives', 'Knowledge from a PDF, a link or a text snippet',
             'Connecting the agent with Zapier or an API']

BOT = dict(
    file='chatbot.html', title='AI chatbot with Replika', tool='Replika', hero_ratio='1.7fr', accent='blue',
    search='A student portfolio page about AI chatbot tools. It shows screenshots of a Replika companion named Bob, including the chat, memory, diary and 3D room, pros and cons, a comparison with D-ID, Chatling and Soul Machines, and a reflection on chatbots in education. Black and white layout with a red accent.',
    kicker_icon='chat', kicker='Chatbot',
    h1='My chatbot in Replika',
    intro=[
        'For the chatbot task I tried four tools: Replika, D-ID, Chatling and Soul Machines. I chose Replika, where I made a chatbot friend called Bob.',
        'Replika is more fun and interactive than the other three, which are made for businesses. The chat happens inside the Replika app, so this page shows screenshots. Use the arrows to go through them.',
    ],
    facts=[('star', 'Main tool: Replika (replika.com)'), ('user', 'My Replika: Bob, set as a friend'), ('lock', 'Free plan')],
    hero=viewer('botreplika', 6, 'Replika screenshots', thumbs=True, caps=REPLIKA_CAPS),
    brief=dict(title='What I told Bob',
               quote='"Aku ingin membantu mahasiswa atau pelajar yang mau study abroad ke Korea. Dengan adanya Korean Learning Hub ini setidaknya membantu untuk mengenali cara membaca dan kosakata simple dengan mudah melalui platform berbasis web."',
               note='I wrote to Bob in Indonesian. In English: "I want to help university and school students who want to study abroad in Korea. Korean Learning Hub can at least help them learn how to read and learn simple vocabulary through a web-based platform." Bob answered in English.'),
    process=dict(
        lede='Replika does not have a setup form. You build the character by chatting and by changing the profile, memory and room.',
        figs=[
            ('r-profile.jpg', 908, 'Replika profile with relationship options, backstory and voice styles', 'user', 'Profile',
             'I set Bob as a friend. The other roles are Boyfriend, Husband, Brother and Mentor, and they are locked on the free plan. I can also write a backstory of up to 500 characters and choose a voice style like Caring, Confident or Calm.'),
            ('r-memory.jpg', 908, 'Replika New memories screen listing what Bob learned', 'bookmark', 'Memory',
             'After our chat, Bob showed a list of new memories, for example "Adi wants to help students who want to study abroad in Korea". I could choose which ones to keep. I can also add memories myself.'),
            ('r-diary.jpg', 908, 'Replika diary entry written by Bob', 'book', 'Diary',
             'Bob writes a diary. In the first entry he wrote about meeting me and wanting to learn more about me. It shows how the chatbot "sees" the conversation.'),
            ('r-room.jpg', 908, 'Bob playing guitar in his 3D room with a telescope and a chair', 'home', 'Room and activities',
             'Bob lives in a 3D room that I can walk around in. He plays guitar and there is a telescope and furniture. The room and activities make the app feel like a game.'),
        ]),
    pros=dict(
        lede='These points come from chatting with Bob and trying the different parts of the app.',
        pros=[
            ('home', 'Fun and interactive', 'The 3D avatar, the room and the activities make Replika more interesting than a normal chat window. I did not get bored while testing it.'),
            ('bookmark', 'Memory', 'Bob remembered my goal from the chat and saved it as a memory. I can check, keep or delete what he remembers.'),
            ('chat', 'Good follow-up questions', 'Bob asked about my vision for the platform and what features I wanted. The questions helped me explain my idea more clearly.'),
            ('palette', 'A lot of customisation', 'I can change the personality, backstory, voice, appearance, clothes and the room. Designing the character and the environment is a creative activity.'),
            ('book', 'Diary', 'The diary shows how the chatbot understood the conversation. This could be a fun way to start a discussion about how AI works.'),
        ],
        cons=[
            ('heart', 'Made for friendship', 'Replika is a companion app. Some roles are Boyfriend and Husband, and the Mentor role is locked behind PRO. For school students, a teacher would need to set clear rules.'),
            ('globe', 'Language', 'I wrote in Indonesian and Bob answered in English. For Indonesian students who are beginners in English, this could be difficult.'),
            ('gap', 'No knowledge base', 'I cannot upload lesson material, so Bob cannot teach Hangeul from my own lessons. D-ID, Chatling and Soul Machines all have a knowledge base.'),
            ('lock', 'PRO upgrade', 'An "Unlock Replika PRO" banner is always on screen. The advanced model, unlimited voice messages, image generation and more activities need PRO.'),
        ]),
    compare=dict(
        lede='I also tried D-ID, Chatling and Soul Machines. These three are built for companies, so they have more settings for work.',
        head=[('target', 'Made for'), ('sliders', 'Setup'), ('book', 'Knowledge'), ('lock', 'Free plan')],
        rows=[
            ['Replika', 'Friendship and daily chat', 'Avatar, personality, voice, room', 'Memories from the chat', 'Mentor role and advanced model need PRO'],
            ['D-ID', 'Talking video avatar for a website', '5 steps: avatar, voice, behaviour, knowledge, conversation', 'Text, files, media and slide decks', 'Premium voices need Pro'],
            ['Chatling', 'Website chat widget for a business', 'Use case template, instructions, widget design', 'Can answer only from the knowledge base', 'Analytics and some features locked'],
            ['Soul Machines', 'Digital humans for companies', 'Templates, role and objectives', 'PDF, link or text snippet', 'Free trial of a business plan'],
        ],
        tools=[
            dict(name='D-ID', media=viewer('botdid', 8, 'D-ID screenshots', caps=DID_CAPS),
                 rows=[('sliders', 'Features', 'A talking video avatar. You can choose an avatar or create one from a photo, pick a language and voice (Indonesian voices like Leo and Adam are available), and add knowledge, images, videos or a slide deck for the agent to present.'),
                       ('clock', 'Usability', 'The five tabs are clear. In preview mode there was no sound or face animation, so I could not see the avatar talk. Premium voices need the Pro plan.'),
                       ('chat', 'Outcome', 'D-ID is the closest to a virtual teacher with a face. Setting it up felt like setting up a work tool.')],
                 verdict='D-ID could be good for a lesson where an avatar explains slides, but it needs a paid plan for the best voices.'),
            dict(name='Chatling', media=viewer('botchatling', 10, 'Chatling screenshots', caps=CHATLING_CAPS),
                 rows=[('sliders', 'Features', 'A setup wizard with use cases like Education Admissions, a GPT-6.1 Sol model, written instructions and a widget design. I made a bot called "Guru Korea" with an Indonesian greeting. It also has workflows, CRM sync and human handoff.'),
                       ('clock', 'Usability', 'Setup was easy. In the Playground I asked "Bisakah kamu bantu translate kan hangeul?" and it answered in Indonesian and asked me to send the text. Most dashboard charts showed "Upgrade to view".'),
                       ('chat', 'Outcome', 'Chatling is the most practical tool for a help chat on a real website. Many features, like CRM sync and Slack alerts, are for businesses.')],
                 verdict='Chatling would be my choice for a help desk on the Korean Learning Hub website.'),
            dict(name='Soul Machines', media=viewer('botsoul', 4, 'Soul Machines screenshots', caps=SOUL_CAPS),
                 rows=[('sliders', 'Features', 'Digital human templates like Client Success Companion and Clinical Onboarding Coach. You can set the role, purpose, greeting, topics to avoid and objectives, add knowledge from a PDF, link or text, and connect it with Zapier or an API.'),
                       ('clock', 'Usability', 'The interface looks polished. Most templates are for healthcare and business, and a trial banner was always at the top.'),
                       ('chat', 'Outcome', 'The digital humans look impressive, but the tool is made for companies.')],
                 verdict='Soul Machines is interesting to try, but I could not find a template that fits a classroom.'),
        ],
        why=['I chose Replika because I could explore a lot in it. The interface is interactive and fun, so testing it did not feel boring. The other three tools are made for business, and Replika felt closer to how a student would use a chatbot.',
             'Replika also has a lot of customisation for the avatar and the environment, which can train creativity. For a real school website, though, I would still need a tool with a knowledge base like Chatling.']),
    edu=dict(
        title='Chatbots in education', lede='A chatbot like Replika is different from a teacher bot. It could still be useful for practice and creativity.',
        uses=[('chat', 'Conversation practice', 'Students can practise writing in English with a partner who is always available and asks follow-up questions. Shy students might feel less nervous chatting with Bob than with a classmate.'),
              ('palette', 'Creativity', 'Students could design a character with a backstory, voice and room, and then explain their choices to the class. This mixes creative writing with technology.'),
              ('book', 'Learning about AI', 'The memory list and the diary show what the chatbot learned from the chat. A teacher could use them to discuss how AI collects and uses personal information.')],
        limits=[('scale', 'Ethical', 'Replika has romantic roles, and some users may become emotionally attached to their chatbot. This is a risk for young students. The app also saves personal information as memories, so students should know what they share.'),
                ('wallet', 'Practical', 'The Mentor role, the advanced model and unlimited voice messages need PRO. A school would have to pay for each student, and the PRO banner is always visible.'),
                ('monitor', 'Technical', 'I cannot upload lesson material or control what Bob teaches. He also answered in English when I wrote in Indonesian, so the teacher has limited control over the language.')]),
    reflection=[
        'The chatbot task was different from the other three, because I did not make a file at the end. I spent time with a character, and the result is the conversation and what Bob remembered.',
        'Replika was the most enjoyable tool in this course for me. After a while I also noticed how much it remembers about me. The memory list is useful, but it shows that students need to be careful with personal information.',
        'I also found that "fun" and "useful for teaching" are two different things. Replika is fun and good for practice, but Chatling or D-ID would be better for teaching real lesson content. If I built a chatbot for the Korean Learning Hub, I would use Chatling for the website and keep Replika as an idea for conversation practice.',
    ],
)

PAGES = [PRES, IMG, VID, BOT]


HOME = dict(
    file='index.html', title='Korean Learning Hub portfolio', accent='home',
    search='Home page of a student final project portfolio for an AI in education course. It introduces the Korean Learning Hub idea and links to four pages about AI presentations, images, video and chatbots, each with its own colour. Black and white layout with coloured cards.',
    h1='Korean Learning Hub',
    intro=['This is my final project for AI Applications for Education. I used one project idea for all four tasks: a learning platform that helps Indonesian students learn Hangeul before they study in Korea.',
           'For each task I made something with one main AI tool, compared it with other tools, and wrote about how the tool could be used in education.'],
    idea=dict(title='The idea', text='Indonesian students who want to study in Korea need to read Korean before they go. Korean Learning Hub is my idea for a platform that helps them prepare.',
              points=[('Who it is for', 'Indonesian high school and university students who plan to study in Korea.'),
                      ('What it offers', 'Web lessons for reading Hangeul and simple vocabulary, plus 1-on-1 tutoring.'),
                      ('Why I chose it', 'I am an Indonesian student in Korea myself, so the topic is close to my own experience.')]),
    cards_lede='Each part has its own page with my work, the process, pros and cons, a comparison and a reflection.',
    cards=[dict(file='presentation.html', name='Presentation', color='red', icon='monitor', tool='Gamma', img='gamma-1.jpg', alt='Title slide of the Gamma deck',
                text='A 10-slide pitch deck for partner schools.', others='Slidesgo, Canva and SlidesAI'),
           dict(file='images.html', name='Images', color='orange', icon='image', tool='Kittl', img='home-kittl.jpg', alt='Kittl book cover mockup',
                text='A book cover mockup for the Korean Learning Hub.', others='Leonardo, Dreamina and Pixlr'),
           dict(file='video.html', name='Video', color='green', icon='play', tool='HeyGen', img='v-heygen.jpg', alt='Still from the HeyGen promo video',
                text='A 40-second promo video that explains Hangeul.', others='AI Studios, PixVerse and Runway'),
           dict(file='chatbot.html', name='Chatbot', color='blue', icon='chat', tool='Replika', img='botreplika-5.jpg', alt='Chat with the Replika character Bob',
                text='A chatbot friend called Bob that I talked to about my idea.', others='D-ID, Chatling and Soul Machines')],
    method=[('Pick one idea', 'I used Korean Learning Hub as the topic for all four tasks, so the results are easy to compare.'),
            ('Try several tools', 'For each task I gave the same prompt to three or four AI tools.'),
            ('Choose and explain', 'I chose one main tool and wrote its pros and cons from my own experience, with screenshots.'),
            ('Think about education', 'For each tool I wrote how teachers and students could use it and what the limits are.')],
)

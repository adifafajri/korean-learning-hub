from build import viewer, shot, video

# Presentation page

PRES = dict(
    file='presentation.html', title='AI presentations with Gamma', tool='Gamma', accent='red',
    search='A student portfolio page about making a pitch deck with AI presentation tools. It shows the final Gamma deck in a slide viewer, screenshots of the process, pros and cons, a comparison with Slidesgo, Canva and SlidesAI where each deck can be paged through, and a reflection on AI presentation makers in education. Black and white layout with a red accent.',
    kicker_icon='monitor', kicker='Presentation',
    h1='My Gamma presentation',
    intro=[
        'For the presentation part of my final project, I made a pitch deck for my project idea, Korean Learning Hub. Korean Learning Hub is a learning platform for Indonesian students who want to continue their study in Korea. The platform teaches how to read Hangeul and basic vocabulary through web lessons, and it also offers 1-on-1 tutoring.',
        'To compare the tools fairly, I gave almost the same request to four AI presentation tools, which are Gamma, Slidesgo, Canva and SlidesAI. In the end I chose the deck from Gamma as my main work, because it was the one I would feel comfortable presenting in front of a partner school. You can click through the Gamma deck here, and the other three decks are further down this page.',
    ],
    facts=[('star', 'Main tool: Gamma (gamma.app)'), ('list', '10 slides, free plan'), ('target', 'Audience: partner schools')],
    hero=viewer('gamma', 10, 'Gamma', thumbs=True),
    brief=dict(title='My prompt',
               quote='Make a pitch deck for a Korean learning hub for Indonesian students, with a web-based program and a 1-on-1 program. Make it colourful and use a different colour for each slide. Keep the sentences short so they are easy to read. Use 10 to 14 slides, starting with the introduction, then data, market, programs and features.',
               note='This is a tidier version of the prompt I typed in Gamma. The original can be seen in the top left of Figure 3. I used the same idea for the other three tools so that the results can be compared.'),
    process=dict(
        lede='Gamma has an agent mode that works through chat, so making the deck felt more like a conversation than filling in a form. These are the main steps, with screenshots from my own process.',
        figs=[
            ('shot3.jpg', 908, 'Gamma agent chat with a setup form asking who the deck is for and which language to use', 'chat', 'Setup questions',
             'After I sent my prompt, the agent first repeated my request in its own words to check that it understood. Then it showed a small form with two questions, who I am pitching to and which language to use. I answered partner schools or institutions, and English with some Indonesian terms. I think these two answers changed the tone of the whole deck, because the first slide directly says "For partner schools and institutions".'),
            ('shot1.jpg', 908, 'Gamma searching the web and listing sources about Korean learning demand in Indonesia', 'search', 'Web search',
             'Before making the slides, Gamma searched the web for data about Korean learning demand in Indonesia and internet users from DataReportal, and it listed all the sources it used. What surprised me was a short note where it explained that 212 million internet users is a different number from the number of people learning Korean. So it did not simply put the biggest number into my deck.'),
            ('shot2.jpg', 908, 'Gamma review screen with an editable slide outline', 'list', 'Outline review',
             'Gamma then showed me the full outline of the deck before it designed anything. In this step I could drag the slides to change the order and edit the points on each slide. For me this was very helpful, because it is much easier to fix the story at the outline stage than to fix ten finished slides one by one.'),
            ('shot4.jpg', 908, 'Gamma editor with the Styles panel open', 'sliders', 'Editing',
             'After the deck was made, I tried the editing features. In the Styles panel I could change the fonts, colours, logo and chart style for all slides at once. There are also quick buttons like "Make it more visual" and "Shorten text", so when one slide had too much text, I could fix it with one click without writing a new prompt.'),
        ]),
    pros=dict(
        lede='I made and edited this deck several times, so these points come from my own experience with Gamma.',
        pros=[
            ('target', 'It understood my audience', 'The best part of Gamma for me was that it asked who the deck was for. Because I answered "partner schools", the whole deck was written like an invitation to schools, starting from the first slide. When I compared this with Slidesgo, the difference was easy to see. Slidesgo turned my idea into a request for sponsorship money, which was not what I wanted at all.'),
            ('shield', 'It was honest about missing data', 'On some slides Gamma could not find a reliable number, so it wrote a note like "Learner count, figure and source to be added". To be honest, at first I was a little disappointed, because the deck looked unfinished. However, after I saw that Slidesgo invented numbers for a pilot program that never happened, I started to think that Gamma\'s way is much safer, especially for a pitch to real schools.'),
            ('palette', 'The design followed my prompt', 'I asked for a different colour on each slide and short sentences, and Gamma followed both. The pictures also matched the topic of each slide. For example, the demand slide shows Korean food and the web program slide shows a student with a laptop and headphones. In my opinion it was the most attractive deck among the four tools.'),
            ('chart', 'Diagrams for ideas', 'On the market slide, Gamma changed my list of learner groups into a diagram by itself. I did not ask for this, but when I looked at the slide, I understood the market faster than I would with a normal bullet list.'),
            ('sliders', 'Easy to customise', 'Even though I am not a designer, I could change fonts, colours, layouts and single slides in just a few clicks. I felt that the tool is friendly for beginners but still gives enough control to make the deck look the way I want.'),
        ],
        cons=[
            ('lock', 'The free plan stops at 10 slides', 'The biggest problem I had was the free plan limit. Gamma first planned 13 slides, but because the free plan only allows 10 slides, it cut the deck. As a result, the pricing, roadmap and closing slides were removed, and my pitch now ends on the "How it works" slide. A pitch deck without a closing slide does not ask the school to do anything, so I would have to add this last slide by myself.'),
            ('gap', 'The missing data is still missing', 'The notes for missing data are honest, but they also mean that the deck is not ready to present yet. Before I could use it in a real meeting, I would need to find the learner count and the market size myself and check where these numbers come from.'),
            ('image', 'AI photos of people', 'The image setting in my deck was "AI images", so the photos of students and the tutor look like real people, but they are not. I personally felt a little uncomfortable about this. If I presented this deck to a real school, they might think these are our real students and tutors, so I would replace them with real photos.'),
            ('tag', 'Gamma badge', 'On the free plan, every slide has a small "Made with Gamma" badge in the corner. It is not a big problem for a class assignment, but it would look less professional in a real partnership proposal.'),
        ]),
    compare=dict(
        intro=['I made the same pitch deck in Gamma, Slidesgo, Canva and SlidesAI. To sum up the four tools in one line each, Gamma was the best at understanding the purpose and at design, Slidesgo made the longest deck but with made-up data, Canva had the strongest data with sources, and SlidesAI did the most careful research but was slow and plain to look at. A closer look at the other three tools is below, and you can click through each deck yourself.'],
        head=[('clock', 'Ease of use'), ('palette', 'Design'), ('chart', 'Content and data'), ('target', 'Good for')],
        rows=[
            ['Gamma', 'Chat, setup form, outline I can edit', 'Bold, one colour per slide, matching pictures', 'Web search with sources, gaps left open', 'A deck to present'],
            ['Slidesgo', 'Simple, few steps', 'One soft template, small text', 'Long, with some made-up numbers', 'A long first draft'],
            ['Canva', 'Slow to generate', 'Clean and colourful, almost no pictures', 'Statistics with a source line', 'Slides with data'],
            ['SlidesAI', 'Many confirm steps', 'Yellow theme, small typewriter font', 'Notes on competitors, prices and risks', 'Research notes'],
        ],
        tools=[
            dict(name='Slidesgo', media=viewer('slidesgo', 12, 'Slidesgo'),
                 rows=[('sliders', 'Features', 'Slidesgo makes a whole deck from one of its templates. After the deck is made, there are buttons to make the text shorter or longer, which is useful when one slide has too many words.'),
                       ('clock', 'Usability', 'Among the four tools, Slidesgo had the simplest interface and the fewest steps, so I got a result very quickly. However, when I wanted to change the design, I had to edit each element one by one, and this took a long time.'),
                       ('chart', 'Outcome', 'Slidesgo gave me 12 slides, which is the longest deck. But when I read it carefully, I found some serious problems. The "Pilot Traction" slide says that 120 students enrolled, 85% completed the course and the NPS is 62, but there was never any pilot program, so these numbers are completely made up. The last slide also still has the template contact text "youremail@freepik.com", and the writing style sounded very AI to me.')],
                 verdict='In my opinion, Slidesgo gives a lot of information, but it does not feel like a real presentation. I would only use it to make a quick first draft, and I would check every number after that.'),
            dict(name='Canva', media=viewer('canva', 13, 'Canva'),
                 rows=[('sliders', 'Features', 'In Canva, the AI deck opens in the normal Canva editor. So after the AI finishes, I can use all the usual Canva tools to edit it.'),
                       ('clock', 'Usability', 'Generating the deck took longer than the other tools, and I had to wait quite a while. Editing afterwards was easy for me, because I have used Canva many times before for other assignments.'),
                       ('chart', 'Outcome', 'Canva made 13 clean slides with big numbers. For example, one slide says 86.5% of surveyed Indonesians like Korean culture, and another says only about 16% pass EPS-TOPIK. Most of these slides have a source line at the bottom, which made me trust the data more. The weak point is that the deck has almost no pictures, so it looks flat and a little boring compared to Gamma.')],
                 verdict='Canva had the best content among the four tools. If I could combine the design of Gamma with the data of Canva, I think it would be the perfect pitch deck.'),
            dict(name='SlidesAI', media=viewer('slidesai', 10, 'SlidesAI'),
                 rows=[('sliders', 'Features', 'SlidesAI builds the deck in many small stages, and it asks the user to confirm each stage before moving to the next one.'),
                       ('clock', 'Usability', 'I had to press confirm again and again, so it took a long time to get the final deck. I understand that the steps are there to give more control, but for me it felt slow and repetitive.'),
                       ('chart', 'Outcome', 'The research in SlidesAI was surprisingly careful. It compared competitors such as TTMIK, EduPoint and italki with their prices, and it even had a slide about risks, which the other tools did not have. However, it ignored my request for a different colour on each slide and used yellow for the whole deck. The small typewriter-style font is also hard to read, especially from the back of a classroom.')],
                 verdict='I would use the research from SlidesAI as notes, but I would need to redesign every slide before presenting it.'),
        ],
        why=['In conclusion, if I imagine the four tools as members of a group project, Gamma is the designer who asks good questions before starting, Canva is the friend who always brings data with sources, SlidesAI is the careful but slow researcher, and Slidesgo is the fast writer who sometimes makes things up. For a pitch to real schools, I needed someone who understands the audience and does not invent facts, so I chose Gamma.',
             'Gamma was not perfect, because of the 10-slide limit and the missing data. Still, a slide with an empty space can be fixed by checking the real data, while a slide with a fake number can make the audience believe something wrong. That was the main reason for my choice.']),
    edu=dict(
        title='Potential and limitations in education', lede='I think AI presentation tools like Gamma are easy to imagine in a classroom, both for teachers and for students. Below I wrote how I would use it and what problems I found.',
        uses=[('board', 'For teachers', 'Teachers spend a lot of time making slides for every lesson. For example, a Korean teacher in Indonesia could put her lesson plan into Gamma, get a clear deck in a few minutes, and then use the saved time to prepare speaking activities. Because Gamma asks about the audience and language, she could also make an English version, an Indonesian version, or an easier version for beginner students from the same material.'),
              ('student', 'For students', 'For students, I think the outline step is the most useful part. A teacher could ask students to write their own outline first, then compare it with the outline from Gamma, and only after that generate the slides. In this way, students still have to think about the structure of their presentation by themselves, and the AI is used to help with the design.'),
              ('book', 'For research skills', 'Gamma shows the sources it used and leaves notes when it cannot find data. A teacher could turn these empty parts into small research tasks, for example "find the real number of Korean learners in Indonesia and write where the number comes from". This could teach students that AI is a starting point and that they still need to check the information.')],
        limits=[('scale', 'Ethical', 'The first problem is trust in the content. AI images can show people who do not exist, and as I saw with Slidesgo, some tools can make up statistics. Students who are in a hurry might copy these slides into their assignment without checking. It is also difficult for a teacher to know how much of a deck made in ten minutes is really the student\'s own work.'),
                ('wallet', 'Practical', 'The second problem is cost. The free plan cut my deck from 13 to 10 slides and removed the most important ending. If a school wants to use Gamma regularly, it would probably need paid accounts. In addition, Gamma needs a stable internet connection, which is still not available in every school in Indonesia.'),
                ('monitor', 'Technical', 'Lastly, Gamma makes slides as web cards, so the deck may need extra fixing after exporting it to PowerPoint or Google Slides, which many schools still use. The AI also does not know the class. It cannot know which topic the students found difficult last week, so the teacher still has to adjust the content.')]),
    reflection=[
        'Before this project, I judged AI presentation tools mostly by how nice the slides looked. After making the same deck four times, my opinion changed. Now I pay more attention to what a tool does when it cannot find information. Slidesgo filled the gap with numbers that were not true, Canva used data with sources, and Gamma left the gap open for me to fill. For a presentation in front of real people, I think only the last two are safe to use.',
        'I also realised that what I liked the most about Gamma was the questions, even more than the design. It asked me who the audience was, which language to use, and whether the outline made sense. When I answered these questions, I had to think about my own project more clearly. I think this is important in education, because a tool that asks questions makes the student think, while a tool that only gives answers can easily do the thinking for the student.',
        'For my next presentation, I plan to start with Gamma to build the structure and design quickly, then check every number with a real source, and finally practise the story by myself. In my opinion, AI can make the slides, but the person presenting still has to understand the content well.',
    ],
)

# Images page

IMG = dict(
    file='images.html', title='AI images with Kittl', tool='Kittl', hero_ratio='1fr', accent='orange',
    search='A student portfolio page about making a book cover mockup with AI image tools. It shows the final Kittl cover, screenshots of the Kittl Creative Agent, pros and cons, the same book from Leonardo, Dreamina and Pixlr side by side, and a reflection on AI images in education. Black and white layout with an orange accent.',
    kicker_icon='image', kicker='Images',
    h1='My Kittl book cover',
    intro=[
        'For the image part, I made a book cover mockup for the same project, Korean Learning Hub. I imagined that the platform also has a printed book for learning Hangeul, so I asked AI tools to make a mockup of the book.',
        'I tried four AI image tools, which are Kittl, Leonardo, Dreamina and Pixlr. I chose the result from Kittl as my main work, because the title was spelled correctly and the design looked clean and modern, like a real product photo. The process and the results from the other tools are explained below.',
    ],
    facts=[('star', 'Main tool: Kittl (kittl.com), Creative Agent'), ('grid', '4 cover options'), ('target', 'For self-study learners of Hangul')],
    hero='<figure class="cover"><img src="img/img-kittl.jpg" alt="Kittl result, a blue hardcover book titled Korean Learning Hub with orange, yellow and blue shapes, standing on a blue block" width="832" height="1248" fetchpriority="high"></figure>',
    brief=dict(title='My prompt', quote='Create a mockup book for a learning platform called Korean Learning Hub.',
               note='This is how my prompt started in all four tools. In Kittl, I added more details by answering its questions (Figure 1), and later I asked it to add a subtitle, because the book is meant for Indonesian students who want to study in Korea (Figure 3).'),
    process=dict(
        lede='In Kittl I used the Creative Agent, which works through chat. Similar to Gamma in my presentation part, it asked me some questions first before making any image.',
        figs=[
            ('kshot1.jpg', 867, 'Kittl Creative Agent asking four questions about the book', 'chat', 'Four questions',
             'After I typed my prompt, Kittl did not make an image right away. It first asked four questions with answer buttons: what the book teaches, who the book is for, what kind of look the cover should have, and how many options I wanted. I chose Hangul basics, self-study learners, clean and modern, and four options. For me, clicking the answers was much easier than writing a long and detailed prompt by myself.'),
            ('kshot2.jpg', 867, 'Four book mockups from Kittl in different styles', 'grid', 'Four options',
             'Kittl then made four different covers at the same time. Each one had a different style, from a calm ivory and coral design to a bold geometric one. Kittl recommended the ivory and coral cover, but I chose the blue, orange and yellow cover, because it looked more friendly and it stands out better on a screen.'),
            ('kshot3.jpg', 908, 'Kittl chat where the update costs 20 tokens and only 18 are left', 'coin', 'Not enough tokens',
             'After choosing the cover, I asked Kittl to add a simple subtitle, because the book is for Indonesian students who want to study abroad. Kittl suggested "Korean for Indonesian Students Studying in Korea" and asked which cover to update. However, the update needed 20 tokens and I only had 18 tokens left. So unfortunately, my final cover does not have the subtitle.'),
            ('kshot4.jpg', 867, 'Kittl Discover page with mockups and templates', 'layout', 'Templates and mockups',
             'Besides the Creative Agent, Kittl also has a big library of templates, mockups and trend styles on the Discover page. Because of this, Kittl felt like a full design tool with AI inside it, and I could continue editing the cover or use the design for other things like posters.'),
        ]),
    pros=dict(
        lede='These points come from my own time with the Creative Agent, from the first question until my tokens ran out.',
        pros=[
            ('type', 'Correct text', 'The most important strength of Kittl was the text. All four covers wrote "Korean Learning Hub" correctly, without any spelling mistakes. This sounds simple, but two of the other tools could not do it, so for a book cover where the title is the most important part, this made a big difference.'),
            ('chat', 'Help with the prompt', 'The four questions helped me turn my one-line prompt into a clear design brief. I did not need to know design words like "editorial" or "geometric" to get a good result, because Kittl gave me the options to choose from.'),
            ('grid', 'Several options at once', 'Getting four styles at once was very useful. When I put them side by side, it was easier to decide which style I liked and which style fits a learning book.'),
            ('palette', 'Clean mockups', 'The books in Kittl\'s mockups stand on simple blocks with soft light, so they look like product photos from a real publisher. Compared to Leonardo, the design is not crowded, and the title is easy to read.'),
            ('layout', 'Extra design tools', 'Templates, mockups and social media layouts are all in the same app. So if I wanted to make a poster or an Instagram post for Korean Learning Hub later, I could use the same cover design there.'),
        ],
        cons=[
            ('coin', 'Tokens run out fast', 'The biggest disappointment was the token system. One small edit, adding a subtitle, cost 20 tokens and I only had 18. Because I was only 2 tokens short, I could not add the most important information for my target users. I felt that the free plan is enough for trying Kittl, but not enough to finish a design properly.'),
            ('eye', 'Shapes that look like Hangul', 'The orange and blue shapes on my cover look like Korean letters, but when I looked closely, I do not think they spell a real Korean word. For a normal book this is fine as decoration. However, for a book that teaches Hangul, beginners might think these shapes are real letters, which could confuse them.'),
            ('target', 'The audience is not shown', 'Because the subtitle was not added, there is nothing on the cover that shows the book is for Indonesian students. If someone saw this cover, they would only think it is a general Korean learning book.'),
            ('tag', 'Upgrade offers', 'While I was working, a sale banner with a countdown timer stayed at the top of the screen, and the token warning appeared in the middle of the chat. It was a bit distracting and made me feel pushed to upgrade.'),
        ]),
    compare=dict(
        intro=['I asked Kittl, Leonardo, Dreamina and Pixlr to make the same book mockup. To sum up in one line each, Kittl made the cleanest cover with correct text, Leonardo understood my idea the most but put too many things on one cover, Dreamina looked the most professional but changed the title, and Pixlr could not write the title correctly at all. The four results are shown side by side below.'],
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
                 rows=[('sliders', 'Features', 'Leonardo lets the user choose which AI model to use. I chose a GPT image model, because I heard that it is better at writing text inside images.'),
                       ('clock', 'Usability', 'Using Leonardo was simple. I typed the prompt and waited for the result. However, since I used the same type of model that ChatGPT uses, I think I could get a similar picture just by using ChatGPT.'),
                       ('image', 'Outcome', 'Leonardo\'s result understood my idea the most. The cover has the title, an Indonesian subtitle about studying in Korea, a Korean sentence (한국 유학의 시작은 여기서, which means "your study in Korea starts here"), a checklist, and a girl with a backpack looking at Seoul. However, the small text on the round stamp became random letters. Also, there are cherry blossoms, a palace, a tower, tape and stamps all on one cover, so it looks too crowded and very AI-like.')],
                 verdict='Leonardo is good for getting ideas, because it adds many details from the prompt. If I used it, I would remove most of the details to make the cover cleaner.'),
            dict(name='Dreamina', media='<img src="img/img-dreamina.jpg" alt="Dreamina cover" width="1200" height="1200" loading="lazy">',
                 rows=[('sliders', 'Features', 'Dreamina has several strong image models, but most of the better models need a paid plan.'),
                       ('clock', 'Usability', 'It was easy to start, but on the free plan I could only use a few models, so I could not try the best ones.'),
                       ('image', 'Outcome', 'At first look, Dreamina\'s cover looks the most professional, and the Indonesian subtitle is written correctly. But when I read the title, I was surprised. The big title says "Korea Classroom" and the spine says "Korea Beyond Classroom", even though I asked for "Korean Learning Hub". It also drew Namsan Tower twice in the same picture, and added an "AI" mark and a Dreamina watermark.')],
                 verdict='Dreamina\'s image quality is good, but I cannot use a book cover that has the wrong name of the product.'),
            dict(name='Pixlr', media='<img src="img/img-pixlr.jpg" alt="Pixlr cover" width="1024" height="1024" loading="lazy">',
                 rows=[('sliders', 'Features', 'Pixlr has a free AI image generator inside its online photo editor.'),
                       ('clock', 'Usability', 'It was the fastest and simplest of the four tools. I typed the prompt and the picture came back quickly.'),
                       ('image', 'Outcome', 'Unfortunately, the result had many text errors. The title says "Korpea Learmimg Hup", and the small labels are just random letters. The design itself is a common blue textbook style with icons that do not really mean anything.')],
                 verdict='Pixlr may be fine for a simple background picture, but I would not use it for anything that has words on it.'),
        ],
        why=['In conclusion, Leonardo had the richest idea and Dreamina had the most polished look, but Kittl was the only tool that gave me a clean cover with the correct title. I could show it to someone without fixing the title first. The questions at the beginning also helped me decide who the book is for, before any design was made.',
             'From this part, I learned that text is still the weakest point of AI image tools. Two of the four tools could not write a three-word title correctly. For things that people need to read, like a book cover, a poster or a worksheet, I now think correct text is more important than beautiful lighting or details.']),
    edu=dict(
        title='Potential and limitations in education', lede='Teachers make a lot of visual materials like worksheets, posters and slides, but most teachers are not designers. I think AI image tools like Kittl can help a lot here, but there are also some risks.',
        uses=[('board', 'For teachers', 'A teacher could make a cover for a worksheet pack, a poster for a class event, or images for flashcards in a few minutes. Since Kittl gives four options at once, the teacher could even show them to the class and let the students vote for their favourite. This could make students more interested in the material.'),
              ('student', 'For students', 'Kittl\'s questions work like a design brief template. Students could first answer the same questions on paper, such as who the audience is, what the purpose is and what style they want, and then compare their answers with what the AI made. This would teach them to plan before they design.'),
              ('eye', 'For checking images', 'Putting the four covers side by side, like I did on this page, could be a good class activity. Students could try to find the mistakes, like the misspelled title, the wrong name and the tower drawn twice. I think this kind of activity can train students to look at AI pictures more carefully, because many images on social media today are made by AI.')],
        limits=[('scale', 'Ethical', 'AI images can show a culture in a wrong way while looking very confident, like fake Hangul or a famous landmark drawn twice. In a language or culture class this is risky, because beginners usually believe what they see. In addition, it is still not clear who owns AI images, so schools should be careful before printing or selling materials made with them.'),
                ('wallet', 'Practical', 'All the tools I tried had limits on free use, such as tokens, credits or paid models. My subtitle failed because I was only 2 tokens short. If a class of 30 students used these tools at the same time, I think they would reach the limits very quickly unless the school pays for accounts.'),
                ('type', 'Technical', 'Text inside AI images is still not reliable. Pixlr misspelled the title, Dreamina changed it, and Leonardo broke the small text on the stamp. So for learning materials, I think it is safer to make the picture with AI and then add the text manually in an editor like Kittl or Canva.')]),
    reflection=[
        'Before this part, I thought the image task would be the easiest one, because I only had to type a prompt and get a picture. But in reality, the hardest part was the text. All the tools could make a nice-looking book, but two of them could not even write the name correctly. Now, when I look at an AI image, I check the text first before I look at the colours or the details.',
        'I also noticed that the same pattern happened in my presentation part. Gamma and Kittl, the two tools I chose, both asked me questions before making anything. The tools that did not ask questions had to guess what I wanted, and they made more mistakes. I think asking "who is this for?" is also a good habit for students when they make any project.',
        'My Kittl cover is still not finished, because it still needs the subtitle for Indonesian students. If I continue this project, I would add the subtitle myself as normal text. I think this is how I will use AI image tools from now on, letting the AI make the picture and deciding the words by myself.',
    ],
)

# Video page

VID = dict(
    file='video.html', title='AI video with HeyGen', tool='HeyGen', hero_ratio='1.7fr', accent='green',
    search='A student portfolio page about making a promo video with AI video tools. It plays the final HeyGen video, shows screenshots of the HeyGen Video Agent, pros and cons, and the AI Studios and PixVerse videos plus a Runway paywall for comparison, with a reflection on AI video in education. Black and white layout with a green accent.',
    kicker_icon='play', kicker='Video',
    h1='My HeyGen promo video',
    intro=[
        'For the video part, I made a short promotional video for Korean Learning Hub. The goal of the video is to introduce the platform to Indonesian students who are preparing to study in Korea, and to show them why learning Hangeul before leaving is important.',
        'I tried four AI video tools, which are HeyGen, AI Studios, PixVerse and Runway. Only three of them gave me a finished video, because Runway asked me to upgrade first. I chose the video from HeyGen as my main work. It is 40 seconds long, explains Hangeul clearly, and in my opinion the voice sounds the most natural.',
    ],
    facts=[('star', 'Main tool: HeyGen (heygen.com), Video Agent'), ('clock', '40 seconds, 5 scenes, landscape'), ('type', 'English voice with captions')],
    hero=video('heygen.mp4', 'v-heygen.jpg', 1280, 720),
    brief=dict(title='My prompt',
               quote='Create a promotional video for a platform called Korean Learning Hub. It is a platform for students from Indonesia to learn Hangeul for study abroad in Korea.',
               note='This is a tidier version of the prompt I typed in HeyGen (Figure 1). I used the same prompt in AI Studios, PixVerse and Runway so that I could compare the results.'),
    process=dict(
        lede='HeyGen has a Video Agent that plans the video together with the user. Since I only had one free video, I liked that I could check everything before pressing the generate button.',
        figs=[
            ('vshot1.jpg', 908, 'HeyGen start screen with inspiration cards', 'layout', 'Inspiration',
             'When I opened HeyGen, the start screen showed inspiration cards such as brand intros, captions and different formats. This helped me imagine what kind of video I could make before I typed anything. I also noticed a small note under the prompt box saying that free videos can be up to 60 seconds.'),
            ('vshot2.jpg', 908, 'HeyGen plan and review screen with avatar, voice, length and a five scene script', 'list', 'Review before generating',
             'After I sent the prompt, the agent made a plan, chose a music track and added captions automatically. Then it showed everything on one review screen, including the avatar, voice, brand kit, orientation, length (42 seconds) and language. On the right side I could read the full script for all five scenes, so I could make sure the content was correct before using my free video.'),
            ('vshot4.jpg', 908, 'HeyGen finished video with a note about a changed label and a feedback box', 'shield', 'A change to the script',
             'When the video was finished, the agent explained one change it made by itself. It replaced a label that said "Fast to Master" with "Start Here", because the video could not prove how fast students can learn Hangeul. I thought this was impressive, because it means the AI tried not to make a promise that is not true. After that, it asked me to rate the video and choose "Looks great" or "Make changes".'),
            ('vshot3.jpg', 908, 'HeyGen ready to post window with YouTube, Instagram and LinkedIn', 'share', 'Ready to post',
             'HeyGen also has a "Ready to post" window that connects directly to YouTube, Instagram and LinkedIn, and it even fills in the title automatically. For a real promotion campaign, this would save a lot of time, because the video can be published right away.'),
        ]),
    pros=dict(
        lede='I watched my video many times and compared it with the plan HeyGen showed me. These are the things I noticed.',
        pros=[
            ('mic', 'Natural voice', 'The voice of the presenter sounds close to a real person, with normal pauses and a friendly tone. When I compared it with PixVerse, the PixVerse voice sounded robotic, so the difference was easy to hear.'),
            ('book', 'Correct and useful content', 'The video also teaches something useful. Around 0:10 it says that Hangeul has 24 basic letters, 14 consonants and 10 vowels, and around 0:14 it shows all 24 letters with their sounds. I checked this information and it is correct. For a language learning platform, showing real content like this is a good way to prove the value of the product.'),
            ('list', 'I could check everything first', 'Before generating, I could see the script, avatar, voice, captions and length on one screen. Because the free plan only gave me one video, this was very important for me. I did not have to waste my chance on a video with the wrong content.'),
            ('shield', 'Careful with claims', 'As I explained in Figure 3, the agent changed "Fast to Master" to "Start Here" by itself. This was similar to Gamma in my presentation part, which also left a note when it could not find real data. I like tools that try to stay honest.'),
            ('play', 'Real-looking footage', 'Around 0:17 the video shows a real-looking Gangnam subway exit, and later a student in a campus classroom. These shots are mixed with simple graphics like the alphabet grid and a campus checklist, so the video feels close to a real promotion video.'),
        ],
        cons=[
            ('user', 'The presenter does not match the audience', 'The presenter in the video is an avatar called Brianna, who looks like a Western woman. Since the video is for Indonesian students who are going to Korea, I felt that an Indonesian or Korean presenter would be more relatable for the audience. I left the avatar setting on Auto, so HeyGen chose her for me, and with only one free video I could not try another avatar.'),
            ('lock', 'Only one free video', 'The review screen showed that I had only 1 free video. If I wanted to make a second version, for example with a different avatar or a Bahasa Indonesia voice, I would need to pay.'),
            ('tag', 'Watermark', 'On the free plan, a HeyGen logo appears in the corner of every scene. It is not a big problem for a class assignment, but it would not be acceptable for a real promotion video.'),
            ('eye', 'A hard-to-read scene', 'Around 0:07, the scene that introduces the Korean alphabet starts almost empty, with light grey text on a white background. For one or two seconds it is hard to read anything, and it looked like the video was still loading.'),
        ]),
    compare=dict(
        intro=['I gave the same prompt to HeyGen, AI Studios, PixVerse and Runway. To sum up in one line each, HeyGen made the most informative video with the most natural voice, AI Studios made the most beautiful images but had a wrong scene, PixVerse could only make a 5-second clip on the free plan, and Runway did not let me make a video without upgrading. You can play the other two videos below.'],
        head=[('clock', 'Free result'), ('mic', 'Voice and look'), ('book', 'Content'), ('sliders', 'Control')],
        rows=[
            ['HeyGen', '40 s, landscape', 'Natural voice, presenter and real footage', 'Correct Hangeul facts', 'Review screen and feedback in chat'],
            ['AI Studios', '30 s, vertical', 'Cinematic AI images, word-by-word captions', 'One scene shows an English grammar lesson', 'Many questions, scene outline'],
            ['PixVerse', '5 s', 'Looks and sounds like AI', 'Typo in the end card', 'Very little'],
            ['Runway', 'No video on the free plan', ('The video model needed an upgrade, so I only saw the plan', 3)],
        ],
        tools=[
            dict(name='AI Studios', tall=True, media=video('aistudios.mp4', 'v-aistudios.jpg', 720, 1280),
                 rows=[('sliders', 'Features', 'AI Studios has an agent that asks about the video type, the screen layout and the style. After that, it writes a full outline with scene titles, script, visual direction and music, and every scene can be edited before the video is made.'),
                       ('clock', 'Usability', 'The questions made sure that the video matched what I wanted, and the outline was easy to change. However, exporting the final video took a long time, and I had to wait quite long.'),
                       ('play', 'Outcome', 'The result is a 30-second vertical video with warm and cinematic images of students in Seoul, which would be good for Instagram Reels or TikTok. However, around 0:08, a tablet in the video shows a lesson called "Negative Sentences" in English, not in Korean. For a platform that teaches Hangeul, this is a big mistake, and I almost did not notice it the first time I watched.')],
                 extra=shot('vaist.jpg', 'AI Studios outline with key messages and scene details', cap='AI Studios made an 8-scene outline before making the video.').replace('<figure class="">', '<figure style="margin-top:20px">'),
                 verdict='AI Studios had the best planning screen and the most beautiful images. I would use it for short social media videos, but only after checking every scene carefully.'),
            dict(name='PixVerse', media=video('pixverse.mp4', 'v-pixverse.jpg', 1280, 720),
                 rows=[('sliders', 'Features', 'PixVerse makes videos from text or images with its V6 model.'),
                       ('clock', 'Usability', 'It was very fast to start. However, the free plan can only make clips of about 5 seconds, so I could not explore many features.'),
                       ('play', 'Outcome', 'The result is a 5-second clip of a student writing at a desk, followed by an end card. Both the footage and the voice feel clearly AI-generated. Around 0:04, the end card says "Pepare for Your Study Abroad Journey", so the word "Prepare" is misspelled. The learning app on the laptop screen is also made up.')],
                 verdict='Five seconds is too short for a promotion video. I think PixVerse could only be used for one short background shot inside a longer video.'),
            dict(name='Runway', media=shot('vrunway.jpg', 'Runway chat saying video generation is not available on the current plan', cap='Runway asked me to upgrade before making a video.'),
                 rows=[('sliders', 'Features', 'Runway\'s agent planned a 15-second promo with several shots, and it can also make still images or a storyboard.'),
                       ('lock', 'Usability', 'The chat understood my prompt well and explained its plan. But when it was time to generate, it told me that video generation is not available on my current plan, even though my account showed 494 credits.'),
                       ('play', 'Outcome', 'I did not get any video. Instead, Runway offered to make key art or a storyboard for the promo.')],
                 verdict='Because of the paywall, I could not judge the video quality of Runway. For students who do not have a budget, Runway was not usable for this task.'),
        ],
        why=['In conclusion, if I compare the four tools to people making a promotion video, HeyGen is a presenter who knows the topic well, AI Studios is a talented camera person who sometimes films the wrong thing, PixVerse is someone who only has five seconds of time, and Runway is someone who asks for payment before starting. I chose HeyGen, because for a school promotion the most important thing is that the content is correct.',
             'AI Studios had nicer images, but one wrong scene can make people trust the platform less. If a parent saw an English grammar lesson in a video for a Korean course, they would probably ask what the platform actually teaches. HeyGen\'s video talks about Hangeul and life in Korea from start to end, and the information about the alphabet is correct.']),
    edu=dict(
        title='Potential and limitations in education', lede='Making a video by hand takes the most time among the four parts of this project, so I think AI can save teachers the most time here. However, mistakes in a video are also the hardest to notice.',
        uses=[('board', 'For teachers', 'A teacher could turn one lesson, for example the 24 Hangeul letters, into a short video for students to watch at home before class. Then the class time can be used for speaking and writing practice. HeyGen also has a language setting on the review screen, so a Korean teacher in Indonesia could make one version in English and another version in Bahasa Indonesia.'),
              ('student', 'For students', 'Some students are shy to speak in front of a camera. With an avatar, they can still make a video presentation by writing their own script and letting the avatar read it. The review screen also shows them how to plan a video scene by scene, which is a useful skill for any video project.'),
              ('eye', 'For media literacy', 'Students could watch the AI Studios and PixVerse videos and try to find the mistakes, like the English grammar lesson, the typo in the end card and the fake app on the laptop. This kind of activity can help students think more carefully about the videos they watch on social media.')],
        limits=[('scale', 'Ethical', 'An AI avatar looks like a real teacher, but it is not a real person. I think viewers should always be told that the presenter is AI. In addition, some tools can copy real faces and voices, so schools need clear rules before students make videos using other people\'s faces.'),
                ('wallet', 'Practical', 'Free plans were the biggest problem in this part. HeyGen gave me only one video, PixVerse gave me 5 seconds, and Runway gave me nothing. Video tools are more expensive than slide or image tools, so a school would need a budget to use them regularly.'),
                ('monitor', 'Technical', 'Videos take a long time to export, and the files are large to share. Also, a mistake inside one scene is easy to miss when watching quickly, as I experienced with AI Studios. So a teacher would still need to watch the whole video carefully before showing it to the class.')]),
    reflection=[
        'In the video part, I felt that money mattered the most. For slides and images, I could try most features with a free account. But for video, one tool gave me nothing and another gave me only five seconds. I think students and teachers who do not have a budget can only see a small part of what these video tools can do.',
        'I also learned that I need to watch AI videos more carefully. When I watched the AI Studios video for the first time, I thought it was the best one, because the images were so warm and cinematic. Only when I watched it the second time did I notice the English grammar lesson on the tablet. Because the pictures in a video keep moving, mistakes are easier to miss than on a slide.',
        'After finishing three parts, I noticed that the tools I chose have something in common. Gamma left gaps when it had no data, Kittl asked who the book was for, and HeyGen removed a claim that it could not prove. So now, when I choose an AI tool, I first check whether it is honest about what it knows, and after that I look at how good the result is.',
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
    search='A student portfolio page about AI chatbot tools. It shows screenshots of a Replika companion named Bob, including the chat, memory, diary and 3D room, pros and cons, a comparison with D-ID, Chatling and Soul Machines, and a reflection on chatbots in education. Black and white layout with a blue accent.',
    kicker_icon='chat', kicker='Chatbot',
    h1='My chatbot in Replika',
    intro=[
        'For the chatbot part, I tried four AI chatbot tools, which are Replika, D-ID, Chatling and Soul Machines. In Replika, I made a chatbot friend called Bob and talked to him about my Korean Learning Hub idea.',
        'I chose Replika as my main tool, because I could explore many things in it and the interface was interactive and fun. The other three tools felt more like tools for businesses. Since the conversation happens inside the Replika app, I put screenshots on this page, and you can use the arrows to see all of them.',
    ],
    facts=[('star', 'Main tool: Replika (replika.com)'), ('user', 'My Replika: Bob, set as a friend'), ('lock', 'Free plan')],
    hero=viewer('botreplika', 6, 'Replika screenshots', thumbs=True, caps=REPLIKA_CAPS),
    brief=dict(title='What I told Bob',
               quote='"Aku ingin membantu mahasiswa atau pelajar yang mau study abroad ke Korea. Dengan adanya Korean Learning Hub ini setidaknya membantu untuk mengenali cara membaca dan kosakata simple dengan mudah melalui platform berbasis web."',
               note='I wrote to Bob in Indonesian. In English it means: "I want to help university and high school students who want to study abroad in Korea. With Korean Learning Hub, at least they can learn how to read and some simple vocabulary easily through a web-based platform." Interestingly, Bob answered me in English.'),
    process=dict(
        lede='Replika does not have a setup form like the other tools. The character is built through chatting and by changing the profile, memory and room. These are the main parts I used.',
        figs=[
            ('r-profile.jpg', 908, 'Replika profile with relationship options, backstory and voice styles', 'user', 'Profile',
             'In the profile, I set Bob\'s role as a friend. The other roles are Boyfriend, Husband, Brother and Mentor, but they are locked on the free plan. I could also write a backstory of up to 500 characters to shape his personality, and choose a voice style such as Caring, Confident or Calm.'),
            ('r-memory.jpg', 908, 'Replika New memories screen listing what Bob learned', 'bookmark', 'Memory',
             'After our conversation, Bob showed a list of "new memories" that he learned about me, for example "Adi wants to help students who want to study abroad in Korea". I could choose which memories to keep. There is also a menu to add memories by myself, so I can tell Bob important facts directly.'),
            ('r-diary.jpg', 908, 'Replika diary entry written by Bob', 'book', 'Diary',
             'Bob also writes a diary. In his first diary entry, he wrote about meeting me for the first time and that he hopes to learn more about me. It was interesting, because the diary shows how the chatbot "sees" our conversation from its own point of view.'),
            ('r-room.jpg', 908, 'Bob playing guitar in his 3D room with a telescope and a chair', 'home', 'Room and activities',
             'Bob lives in a 3D room that I can walk around. In the room he plays guitar, and there is a telescope, a chair and other furniture. The room and the activities made Replika feel more like a game than a normal chat app.'),
        ]),
    pros=dict(
        lede='These points come from chatting with Bob and trying the different parts of the app.',
        pros=[
            ('home', 'Fun and interactive', 'The 3D avatar, the room and the activities make Replika much more interesting than a normal chat window. While I was testing it, I did not feel bored at all, and I wanted to explore more parts of the app. For students, I think this kind of interface can make them more willing to practise.'),
            ('bookmark', 'It remembers', 'Bob remembered my goal from our chat and saved it as a memory. I could check what he remembered, keep it or delete it. This made the conversation feel more personal, like talking to a friend who listens.'),
            ('chat', 'It asks questions back', 'Bob also asked me questions. For example, he asked what inspired me to create a Korean learning hub and what features I wanted to include in the web platform. These questions helped me explain my idea more clearly, almost like talking to a friend who is curious about my project.'),
            ('palette', 'A lot of customisation', 'I can change Bob\'s personality, backstory, voice, appearance, clothes and even his room. Designing the character and the environment is a creative activity by itself, so I think it can train creativity, especially for younger students.'),
            ('book', 'The diary', 'The diary shows how the chatbot understood our conversation. I think this could be a fun starting point for a class discussion about how AI "remembers" and interprets what we say.'),
        ],
        cons=[
            ('heart', 'Made for friendship', 'Replika is basically made as a companion app. Some of the relationship roles are Boyfriend and Husband, and the Mentor role, which would be the most useful for learning, is locked behind PRO. If students use Replika for school, a teacher would need to set clear rules about how to use it.'),
            ('globe', 'The language', 'I wrote to Bob in Indonesian, but he answered in English. For Indonesian students whose English is still at a beginner level, this could make the conversation difficult to follow.'),
            ('gap', 'No knowledge base', 'In Replika, I could not upload my own lesson material. This means Bob cannot teach Hangeul based on my lessons, and I cannot control what he teaches. D-ID, Chatling and Soul Machines all have a knowledge base feature for this.'),
            ('lock', 'PRO upgrade', 'An "Unlock Replika PRO" banner is always shown on the screen. The advanced model, unlimited voice messages, image generation and more activities all need PRO, so the free version feels a bit limited after some time.'),
        ]),
    compare=dict(
        intro=['Besides Replika, I tried D-ID, Chatling and Soul Machines. To sum up in one line each, Replika was the most fun and personal, D-ID had a talking video avatar with Indonesian voices, Chatling was the most practical for a real website, and Soul Machines had the most realistic digital humans but was made for companies. You can click through the screenshots of each tool below.'],
        head=[('target', 'Made for'), ('sliders', 'Setup'), ('book', 'Knowledge'), ('lock', 'Free plan')],
        rows=[
            ['Replika', 'Friendship and daily chat', 'Avatar, personality, voice, room', 'Memories from the chat', 'Mentor role and advanced model need PRO'],
            ['D-ID', 'Talking video avatar for a website', '5 steps: avatar, voice, behaviour, knowledge, conversation', 'Text, files, media and slide decks', 'Premium voices need Pro'],
            ['Chatling', 'Website chat widget for a business', 'Use case template, instructions, widget design', 'Can answer only from the knowledge base', 'Analytics and some features locked'],
            ['Soul Machines', 'Digital humans for companies', 'Templates, role and objectives', 'PDF, link or text snippet', 'Free trial of a business plan'],
        ],
        tools=[
            dict(name='D-ID', media=viewer('botdid', 8, 'D-ID screenshots', caps=DID_CAPS),
                 rows=[('sliders', 'Features', 'D-ID makes a talking video avatar. I could choose an avatar or create one from a photo or video, choose the language and voice (Indonesian voices like Leo and Adam are available), and add knowledge, images, videos or even a slide deck that the avatar can present.'),
                       ('clock', 'Usability', 'The setup is divided into five clear tabs: avatar, voice, behaviour, knowledge and conversation. However, in preview mode there was no sound and no face animation, so I could not really see the avatar talking. Some premium voices also need the Pro plan.'),
                       ('chat', 'Outcome', 'Among the four tools, D-ID is the closest to a virtual teacher with a face. But setting it up felt like setting up a work tool, with many business settings like "topics to avoid" and "max response length".')],
                 verdict='I think D-ID could be good for a lesson where an avatar explains slides to students, but it needs a paid plan to use the best voices.'),
            dict(name='Chatling', media=viewer('botchatling', 10, 'Chatling screenshots', caps=CHATLING_CAPS),
                 rows=[('sliders', 'Features', 'Chatling has a setup wizard with use cases such as Education Admissions. I could choose the AI model (GPT-6.1 Sol), write instructions, and design the chat widget. I made a bot called "Guru Korea" with the greeting "Halo, Adakah yang bisa kubantu?". It also has workflows, CRM sync and human handoff.'),
                       ('clock', 'Usability', 'The setup was easy and fast. In the Playground, I asked "Bisakah kamu bantu translate kan hangeul?" and the bot answered in Indonesian and asked me to send the Hangeul text. However, most of the dashboard charts were locked with an "Upgrade to view" label.'),
                       ('chat', 'Outcome', 'Chatling is the most practical tool if I want to put a help chat on a real website. However, many of its features, like syncing contacts to HubSpot or sending Slack alerts, are clearly made for businesses.')],
                 verdict='If I build a real website for Korean Learning Hub, Chatling would be my choice for the help desk chat.'),
            dict(name='Soul Machines', media=viewer('botsoul', 4, 'Soul Machines screenshots', caps=SOUL_CAPS),
                 rows=[('sliders', 'Features', 'Soul Machines makes digital humans. It starts with templates like Client Success Companion, Post-Discharge Medication Coach and Clinical Onboarding Coach. I could set the role, purpose, greeting, topics to avoid and objectives, add knowledge from a PDF, link or text snippet, and connect the agent with Zapier or an API.'),
                       ('clock', 'Usability', 'The interface looks very polished, with a dark theme. However, most templates are for healthcare and business, and a trial banner for the Digital Workforce plan was always shown at the top.'),
                       ('chat', 'Outcome', 'The digital humans look impressive and realistic. But the whole tool is made for companies, and I could not find a template that fits a classroom.')],
                 verdict='Soul Machines was interesting to try, but I do not think it is suitable for students or teachers without changing a lot of settings.'),
        ],
        why=['In conclusion, if I compare the four chatbots to people, Replika is a friendly classmate who likes to chat, D-ID is a teacher on a video call, Chatling is a helpful staff member at a school\'s front desk, and Soul Machines is a professional employee at a big company. Since I wanted a chatbot that is fun and feels personal, I chose Replika.',
             'Replika also lets me customise the avatar and the environment, which I think can train creativity. However, I have to admit that for a real school website, I would still need a tool with a knowledge base, like Chatling.']),
    edu=dict(
        title='Potential and limitations in education', lede='Replika is different from a teacher bot, because it is made for friendship. Even so, I think it could be useful in education for practice, creativity and learning about AI.',
        uses=[('chat', 'Conversation practice', 'Many Indonesian students feel shy to speak English or Korean with real people, because they are afraid of making mistakes. With a chatbot like Bob, they can practise writing and chatting at any time, and Bob keeps the conversation going by asking follow-up questions. I think this can help students build confidence before they talk with real people.'),
              ('palette', 'Creativity', 'Students could design their own character with a backstory, a voice and a room, and then present their choices to the class. This activity mixes creative writing with technology, and students also have to think about how personality is shown through words.'),
              ('book', 'Learning about AI', 'The memory list and the diary show what the chatbot learned from the conversation. A teacher could use these features to start a discussion about how AI collects and uses personal information, which is an important topic for students today.')],
        limits=[('scale', 'Ethical', 'Replika has romantic roles like Boyfriend and Husband, and some users can become emotionally attached to their chatbot. This is a risk, especially for young students. Also, the app automatically saves personal information as memories, so students need to know what they share and should not tell the chatbot private things.'),
                ('wallet', 'Practical', 'The Mentor role, the advanced model and unlimited voice messages all need PRO. If a school wanted to use Replika, it would have to pay for each student, and the PRO banner on the screen could also distract them.'),
                ('monitor', 'Technical', 'I could not upload any lesson material, so I cannot control what Bob teaches. Bob also answered in English when I wrote in Indonesian, so the teacher has limited control over the language. Like any chatbot, Bob could also give wrong information, and beginners might not notice it.')]),
    reflection=[
        'The chatbot part was different from the other three parts, because I did not make a file at the end. I spent time with a character, and the result was our conversation and what Bob remembered about me. It felt more like getting to know someone than making a product.',
        'Replika was the most enjoyable tool for me in this whole project. However, after some time I also noticed how much it remembers about me. The memory list is useful, but at the same time it reminded me that students need to be careful with their personal information when they talk to AI.',
        'From this part, I learned that a fun chatbot and a chatbot for teaching are two different things. Replika is fun and good for practice, but Chatling or D-ID would be better for teaching real lesson content, because they can use a knowledge base. If I built a chatbot for Korean Learning Hub in the future, I would use Chatling on the website for students\' questions, and use the idea of Replika for conversation practice.',
    ],
)

PAGES = [PRES, IMG, VID, BOT]


HOME = dict(
    file='index.html', title='Korean Learning Hub portfolio', accent='home',
    search='Home page of a student final project portfolio for an AI in education course. It introduces the Korean Learning Hub idea and links to four pages about AI presentations, images, video and chatbots, each with its own colour. Black and white layout with coloured cards.',
    h1='Korean Learning Hub',
    intro=['This website is my final project for the AI Applications for Education class. For all four parts of the project, I used one idea called Korean Learning Hub, which is a learning platform for Indonesian students who want to study in Korea.',
           'In each part, I made something with one main AI tool, compared it with three other tools, and wrote about how the tool could be used in education. I used the same project idea on purpose, so that the results from different tools are easier to compare.'],
    idea=dict(title='The idea', text='Indonesian students who want to study in Korea need to be able to read Korean before they go. Korean Learning Hub is my idea for a platform that helps them prepare, starting from the Korean alphabet.',
              points=[('Who it is for', 'Indonesian high school and university students who plan to study in Korea.'),
                      ('What it offers', 'Web lessons for reading Hangeul and simple vocabulary, plus 1-on-1 tutoring.'),
                      ('Why I chose it', 'I am an Indonesian student in Korea myself, so the topic is close to my own experience.')]),
    cards_lede='Each part has its own page with my work, the process, pros and cons, a comparison with other tools, and a reflection.',
    cards=[dict(file='presentation.html', name='Presentation', color='red', icon='monitor', tool='Gamma', img='gamma-1.jpg', alt='Title slide of the Gamma deck',
                text='A 10-slide pitch deck for partner schools.', others='Slidesgo, Canva and SlidesAI'),
           dict(file='images.html', name='Images', color='orange', icon='image', tool='Kittl', img='home-kittl.jpg', alt='Kittl book cover mockup',
                text='A book cover mockup for Korean Learning Hub.', others='Leonardo, Dreamina and Pixlr'),
           dict(file='video.html', name='Video', color='green', icon='play', tool='HeyGen', img='v-heygen.jpg', alt='Still from the HeyGen promo video',
                text='A 40-second promo video that explains Hangeul.', others='AI Studios, PixVerse and Runway'),
           dict(file='chatbot.html', name='Chatbot', color='blue', icon='chat', tool='Replika', img='botreplika-5.jpg', alt='Chat with the Replika character Bob',
                text='A chatbot friend called Bob that I talked to about my idea.', others='D-ID, Chatling and Soul Machines')],
    method=[('One idea', 'I used Korean Learning Hub as the topic for all four parts, so the results are easy to compare.'),
            ('Several tools', 'For each part I gave the same prompt to three or four AI tools.'),
            ('My choice', 'I chose one main tool and wrote its pros and cons from my own experience, with screenshots.'),
            ('Education', 'For each tool I wrote how teachers and students could use it and what the limits are.')],
)

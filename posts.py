"""Blog posts for Petri Palette, written in my own voice.

Each post starts from keyword research (Ahrefs Keywords Explorer, US): one
keyword in the title and slug, and one in every H2. The keywords, with volume
and difficulty, sit in "keywords" and print as a comment at the top of the page.

Citations: a raised number after the sentence, [1] style, linked to the
Citations list at the end. Write {c1}, {c2} in the body for the numbers.
No links to other sites in the body.
"""

CITES = {
    "learn-genetics": "Genetic Science Learning Center. (n.d.). <em>How to extract DNA from anything living</em>. Learn.Genetics, University of Utah. Retrieved December 2, 2026, from https://learn.genetics.utah.edu/content/labs/extraction/howto/",
    "clemson-ginkgo": "Smith, B. H. (2024, October 24). <em>The history of the ginkgo tree</em>. Home &amp; Garden Information Center, Clemson Cooperative Extension. https://hgic.clemson.edu/the-history-of-the-ginkgo-tree/",
    "nagb": "National Assessment Governing Board. (2025). <em>5 things you need to know about NAEP science results</em>. https://www.nagb.gov/powered-by-naep/the-2024-nations-report-card/top-5-things-to-know-about-naep-science-results.html",
    "gallegos": "Gallegos, E. (2025, September 9). <em>Enjoyment of science plummeted along with scores on 8th grade national test</em>. EdSource, republished by LAist. https://laist.com/news/education/enjoyment-of-science-plummeted-along-with-scores-on-8th-grade-national-test",
    "potvin": "Potvin, P., &amp; Hasni, A. (2014). Interest, motivation and attitude towards science and technology at K-12 levels: A systematic review of 12 years of educational research. <em>Studies in Science Education, 50</em>(1), 85&ndash;129. https://doi.org/10.1080/03057267.2014.881626",
    "ainsworth": "Ainsworth, S., Prain, V., &amp; Tytler, R. (2011). Drawing to learn in science. <em>Science, 333</em>(6046), 1096&ndash;1097. https://doi.org/10.1126/science.1204153",
}

POSTS = [
    {
        "slug": "strawberry-dna-extraction",
        "title": "Strawberry DNA Extraction and the Teacher Who Made Me Love Biology",
        "short": "Strawberry DNA and the teacher who started it all",
        "date": "2026-12-02",
        "desc": "The sixth grade biology class, the strawberry DNA extraction lab and the ginkgo tree that turned me from a kid who drew into a kid who loved cells.",
        "img": ("art/dna-helix.webp", 711, 890, "My painting of a gold DNA double helix unzipping across a blue cloud"),
        "keywords": [
            ("strawberry dna extraction", 2000, 4, "primary: title, slug, H2"),
            ("how to extract dna from strawberries", 50, 5, "H2"),
            ("cell cycle", 82000, 12, "H2 as a question"),
            ("ginkgo tree", 34000, 2, "H2"),
            ("amoeba sisters", 2000, 22, "H2"),
            ("science art", 1300, 0, "H2"),
            ("skipped: ginkgo biloba", 82000, 60, "too hard, and the post is about the tree"),
            ("skipped: middle school science teacher", 2400, 0, "job seekers, not this reader"),
        ],
        "cites": ["learn-genetics", "clemson-ginkgo"],
        "body": """
<p>I think I met my future self.</p>
<p>Maybe it was our shared last name or our similar look, but at twelve years old I felt I was destined to be Ms. Butler. She was cool and smart, and she radiated every drop of certainty that I seemed to lack. Her face was splashed with freckles, and she smiled even when people couldn't see it beneath her mask. When I was little, I wanted to be an artist when I grew up. Her class gave me a second answer.</p>

<h2>What is the cell cycle? The lesson that hooked me</h2>
<p>On a warm August morning, my new biology teacher began her lesson.</p>
<p>She covered the cell cycle, a topic so foreign that I was baffled. The cell cycle is the loop a cell goes through to grow, copy its DNA and split into two new cells. Before her class, my elementary school's science education had left me with little more than the rain cycle and my animal groups. Ms. Butler's lesson was closer to an alien language than any English I had ever heard, but I was enthralled.</p>
<p>There was something familiar about microbial life. The harmonic dance within each cell is unique, yet, like a neoclassical painting, intricate and deliberate. Biology felt nostalgic in these hands so used to paintbrushes and pencils, because it's the art of life.</p>

<h2>Strawberry DNA extraction: the day I saw DNA</h2>
<p>For weeks Ms. Butler had been hyping up the experiment.</p>
<p>A joyful buzz filled the room, because that day we were extracting DNA from strawberries. We poured our soupy solution into a vial and stirred. "Isn't it amazing?" Ms. Butler exclaimed, arms thrown in the air and grinning from ear to ear. "That stringy, goopy stuff is the DNA!"</p>

<h2>How to extract DNA from strawberries at home</h2>
<p>You can run this lab in a kitchen.</p>
<p>The University of Utah's Genetic Science Learning Center lists strawberries among the foods you can pull DNA from, and its steps work with basic supplies.{c1}</p>
<ul>
  <li><strong>Mash:</strong> blend the fruit with a little salt and cold water.</li>
  <li><strong>Soap:</strong> stir in liquid dish detergent and let it sit for 5 to 10 minutes. The soap breaks open the cell and nuclear membranes so the DNA can come out.</li>
  <li><strong>Enzyme:</strong> add a pinch of meat tenderizer or a splash of pineapple juice. It cuts away the proteins wrapped around the DNA.</li>
  <li><strong>Alcohol:</strong> pour rubbing alcohol slowly down the side of the glass so it floats on top. The DNA clumps into white strings where the two layers meet.</li>
</ul>
<p>The salt from the first step helps the strands stick together once the alcohol hits them.{c1} The white strings are a mix of DNA and RNA, since the steps pull out both.{c1}</p>

<h2>Why I gave my teacher a ginkgo tree</h2>
<p>Early on, Ms. Butler and I bonded over ginkgo trees.</p>
<p>Our discussions after class went on and on about the ancient tree species. A ginkgo is a living fossil, the only surviving species of a group of trees older than the dinosaurs, with fan-shaped leaves that turn gold in the fall.{c2} She was young and passionate, and her affection for her field was contagious.</p>
<p>At the end of the year, she was off to graduate school and I was off to seventh grade. I wasn't sure I would ever see her again, so as a parting gift I bought two ginkgo saplings. One I gave to her, and the other found its home in my yard. Every spring, the ginkgo outside my window grows its leaves, its trunk a little taller than the year before. I think of its potted twin and wonder if its roots took hold in her mind as they have in mine.</p>

<h2>Amoeba Sisters videos and other ways I kept learning</h2>
<p>Outside of Ms. Butler's class, I was hooked.</p>
<p>Endless Amoeba Sisters videos and science documentaries filtered across my screen. Years later, that little ripple of inspiration has only grown. I've taken every science course I could spare time for, and the summer before my senior year I spent six weeks studying melanoma in a cancer research lab at UAMS.</p>

<h2>From biology class to science art</h2>
<p>Many of my classmates didn't see the beauty of science the way I do.</p>
<p>Many of my peers saw their biology or chemistry course as a dragon to be slain each semester. I believe science is most inspiring when its wonder is witnessed visually. So I returned to my roots: art. I pulled out my palette and got to work in the afternoon sun in my room, and from protein synthesis to cancer cells, I <a href="exhibit.html">painted</a>. Just like Monet's water lilies, science has its own beauty, and Ms. Butler helped me find it.</p>
""",
    },
    {
        "slug": "is-biology-hard",
        "title": "Is Biology Hard? Why So Many Students Decide Science Isn't for Them",
        "short": "Why so many students decide science isn't for them",
        "date": "2026-12-02",
        "desc": "Why biology starts to feel hard once it moves inside the cell, what the 2024 Nation's Report Card says about students and science, and how pictures help.",
        "img": ("hero-boy-painting-960.webp", 960, 640, "A boy in a dark hoodie standing close to a large painting in a museum"),
        "keywords": [
            ("is biology hard", 450, 0, "primary: title, slug, H2"),
            ("why is biology so hard", 50, 0, "H2"),
            ("is biology hard in high school", 70, 0, "H2 as a question"),
            ("girls in stem", 350, 42, "H2"),
            ("why is science important", 900, 3, "H2 as a question"),
            ("how to study biology", 250, 3, "H2"),
            ("skipped: women in stem", 1100, 58, "too hard for a new site"),
            ("skipped: stem for girls", 500, 59, "too hard, and searchers want programs"),
        ],
        "cites": ["nagb", "gallegos", "potvin", "ainsworth"],
        "body": """
<p>I used to think science wasn't for me.</p>
<p>I felt that I wasn't smart enough. Some of my friends still feel that way about science and biology. I made Petri Palette for students in middle school and high school who have always felt that science wasn't for them, to show them that it isn't all that they had put it on the mighty pedestal to be. Really, it's for everybody.</p>

<h2>Is biology hard, or does it just feel that way?</h2>
<p>Biology starts out with things you can see.</p>
<p>Biology is often seen as hard because it gets down to the microscopic level. Instead of anatomy or the rain cycle, it moves to the small chemical level, where it's seen as memorization rather than application in the real world.</p>

<h2>Why is biology so hard once it reaches the cell?</h2>
<p>Researchers have seen the same pattern.</p>
<p>A review of twelve years of studies found that students' interest in science and technology falls as they move up through school.{c3} Many of my peers see their biology or chemistry course as a dragon to be slain each semester. Their language is full of dread as they trudge to class, dragging their bags behind them.</p>

<h2>Is biology hard in high school? What the national numbers say</h2>
<p>The 2024 Nation's Report Card tested eighth grade science for the first time since the pandemic.</p>
<ul>
  <li><strong>Below NAEP Basic:</strong> 38% of eighth graders, up from 33% in 2019.{c1}</li>
  <li><strong>Enjoy science activities:</strong> 52% in 2019, 42% in 2024.{c2}</li>
  <li><strong>Interested in what they learn in science class:</strong> 47% in 2019, 39% in 2024.{c2}</li>
</ul>
<p>Those students are starting high school now.</p>

<h2>Girls in STEM and the students who rule themselves out</h2>
<p>Some students cut themselves off before they even start.</p>
<p>Students are often pressured by their gender, race, socioeconomic status and their own sense of how smart they are, so they cut themselves off before they have touched the surface of STEM. The 2024 results showed girls' science scores falling 5 points since 2019, compared with 3 points for boys.{c2} I want to convince the next little girl who loves to draw that she is brilliant enough to be a scientist.</p>

<h2>Why is science important if you don't plan to be a scientist?</h2>
<p>Science is for everybody.</p>
<p>I want students to see that biological activities really do happen inside them. I hope that changes how students see biology and the sciences, and maybe it influences some of them to become scientists or work in the medical field.</p>

<h2>How to study biology with pictures</h2>
<p>I believe science is most inspiring when its wonder is witnessed visually.</p>
<p>When I paint a stage, I try to feel out what the abstract view of it would be. I think of interphase as stringy, wound up like a ball of yarn, and prophase as loose and floaty. A 2011 paper in the journal Science argued that drawing belongs in science class beside reading and writing, because scientists explain their ideas with pictures.{c4}</p>
<ul>
  <li><strong>Draw the process:</strong> sketch each stage before you memorize its name.</li>
  <li><strong>Give it a feeling:</strong> stringy, floaty, bouncy, pinched.</li>
  <li><strong>Write a title card:</strong> a brief synopsis of what happens in that stage.</li>
</ul>
<p>That is what my paintings are for. This is what these processes look like, and maybe seeing them helps in the classroom.</p>
""",
    },
    {
        "slug": "cell-project-ideas",
        "title": "Cell Project Ideas From a Student Who Paints Cells",
        "short": "Cell project ideas from a student who paints cells",
        "date": "2026-12-02",
        "desc": "How I turn a cell into a painting, from interphase as a ball of yarn to the stages of mitosis, with cell project ideas you can borrow for class.",
        "img": ("art/interphase.webp", 900, 900, "My painting of interphase: a round yellow cell with a dark green nucleus full of tangled yellow and red strands"),
        "keywords": [
            ("cell project ideas", 900, 0, "primary: title, slug, H2"),
            ("what is interphase", 4000, 8, "H2 as a question"),
            ("stages of mitosis", 20000, 3, "H2"),
            ("how to draw a cell", 700, 0, "H2"),
            ("animal cell project ideas", 500, 0, "H2"),
            ("science art", 1300, 0, "H2"),
            ("skipped: cell painting", 700, 5, "searchers mean the lab staining method"),
            ("skipped: cell project", 4700, 0, "searchers want plant cell models"),
        ],
        "cites": [],
        "body": """
<p>I typically try to feel out how the abstract view of a cell would look.</p>
<p>For example, I think of interphase, part of cellular mitosis, as stringy and wound up like a ball of yarn. I try to capture the essence of that cellular activity. Then I make a little card that gives a brief synopsis of what happens in that activity. If you have a cell project coming up for class, here is how I work, plus a few ideas you can borrow.</p>

<h2>Cell project ideas that start with a feeling</h2>
<p>Before I paint, I write down how each stage should feel.</p>
<p>My notes for mitosis read like stage directions: stringy and jumbled for interphase, loose and floaty for prophase, bouncy for anaphase, pinched for telophase. Picking one or two words like these gives a project a direction before you choose a single color.</p>

<h2>What is interphase? Painting a ball of yarn</h2>
<p>Interphase is the stretch when a cell grows and copies its DNA.</p>
<p>The chromosomes are loose and tangled, so no single one stands out yet. My interphase painting shows a round yellow cell with a pale green center, a dark green nucleus full of tangled yellow and red strands, and two small blue centrosomes above it. You can see it in <a href="exhibit.html#interphase">my exhibit</a>.</p>

<h2>The stages of mitosis, one painting at a time</h2>
<p>Mitosis is how one cell becomes two.</p>
<p>After interphase come prophase, metaphase, anaphase and telophase. In prophase the copied chromosomes coil up tight enough to see, so I painted them as small X shapes floating free, with a dashed line where the nucleus is breaking apart. That one is <a href="exhibit.html#prophase">in my exhibit</a> too.</p>
<p>Human cells carry 46 chromosomes, so I painted only a handful to keep each stage easy to read.</p>

<h2>How to draw a cell people can read</h2>
<p>Here is what I keep in mind.</p>
<ul>
  <li><strong>Pick one moment:</strong> show a single stage instead of the whole cycle at once.</li>
  <li><strong>Use fewer parts:</strong> paint only the pieces that matter for that stage.</li>
  <li><strong>Add a title card:</strong> a brief synopsis of what happens, plus one thing to look for.</li>
</ul>

<h2>Animal cell project ideas you can borrow</h2>
<p>These ideas come from my own series.</p>
<ul>
  <li><strong>A stage-by-stage series:</strong> one painting for each stage of mitosis, hung in order.</li>
  <li><strong>A cell through goggles:</strong> paint a pair of lab goggles and fill the lenses with cells. My first one shows cancer cells as hundreds of dots in every size, packed in with no pattern.</li>
  <li><strong>The path of a protein:</strong> follow a gene from DNA to RNA to the Golgi apparatus, which packages the finished protein.</li>
  <li><strong>A museum wall:</strong> frame your work and write a museum label for each piece.</li>
</ul>

<h2>Science art has a long history</h2>
<p>Scientists have drawn cells for centuries.</p>
<p>Robert Hooke sketched cork cells in 1665, and Walther Flemming drew cell division in 1882. Artists today paint cells, neurons and proteins too, and I gathered some of my favorites on <a href="artists.html">my artists page</a>. Art's purpose is to capture and recreate life itself, and biology studies life itself, so to me they are kind of one and the same.</p>
""",
    },
]

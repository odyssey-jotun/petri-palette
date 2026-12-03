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
<p>I was twelve when I decided I wanted to be my biology teacher.</p>
<p>Ms. Butler and I shared a last name, and maybe that made it easier to picture. She was young and quick, with freckles and a smile you could see in her eyes even when she wore a mask. She talked about biology as if teaching it was the luckiest job in the world. Until that year I had answered every "what do you want to be?" with "an artist." Her class gave me a second answer.</p>

<h2>What is the cell cycle? The lesson that hooked me</h2>
<p>Her first big lesson was the cell cycle.</p>
<p>The cell cycle is the loop a cell goes through to grow, copy its DNA and split into two new cells. It has a long growing stretch called interphase, then mitosis, where the copied chromosomes are pulled apart, then the final pinch that makes two cells. That morning it sounded like a foreign language to me. Elementary school had given me the water cycle and the animal groups, and here was a whole world happening inside every living thing.</p>
<p>I didn't understand half of it, and I loved it anyway. Each stage looked like a scene to me. The chromosomes lined up, pulled apart and settled into new homes like dancers in a performance someone had planned with care. My hands were used to paintbrushes and pencils, and biology felt familiar to them. It was the art of life.</p>

<h2>Strawberry DNA extraction: the day I saw DNA</h2>
<p>For weeks Ms. Butler promised us a lab that would change how we thought about living things.</p>
<p>When the day came, the room was buzzing. We mashed strawberries, mixed in our solution, poured it into vials and waited. Then a cloudy white tangle started to rise. Ms. Butler threw her arms in the air. "Isn't it amazing? That stringy, goopy stuff is the DNA!"</p>
<p>Until then DNA had been a word in a textbook and a twisted ladder in a diagram. Now it was something I could see in a tube on my desk. That gap between the word and the thing has stuck with me ever since, and it is the gap I try to close with every painting.</p>

<h2>How to extract DNA from strawberries at home</h2>
<p>You can run this lab in a kitchen.</p>
<p>The University of Utah's Genetic Science Learning Center lists strawberries among the foods you can pull DNA from, and its steps work with basic supplies.{c1}</p>
<ul>
  <li><strong>Mash:</strong> blend or crush the fruit with a little salt and cold water.</li>
  <li><strong>Soap:</strong> stir in liquid dish detergent and let it sit for 5 to 10 minutes. The soap breaks open the cell and nuclear membranes so the DNA can come out.</li>
  <li><strong>Enzyme:</strong> add a pinch of meat tenderizer or a splash of pineapple juice. It cuts away the proteins wrapped around the DNA.</li>
  <li><strong>Alcohol:</strong> pour rubbing alcohol slowly down the side of the glass so it floats on top. The DNA clumps into white strings where the two layers meet.</li>
</ul>
<p>The salt from the first step helps the strands stick together once the alcohol hits them.{c1} One honest footnote: the white strings are a mix of DNA and RNA, since the steps pull out both.{c1}</p>

<h2>Why I gave my teacher a ginkgo tree</h2>
<p>Ms. Butler and I bonded over ginkgo trees.</p>
<p>After class we would talk about them, the fan-shaped leaves and the way the whole tree turns gold in the fall and drops its leaves almost at once. A ginkgo is a living fossil. It is the only surviving species of a group of trees older than the dinosaurs, and its genetics have stayed the same for more than 180 million years.{c2} I loved that something so ancient was growing on ordinary streets.</p>
<p>At the end of the year she left for graduate school, and I knew I might never see her again. So I bought two ginkgo saplings. I gave one to her, and the other grows in my yard. Every spring it puts out new leaves and stands a little taller, and I hope hers is still growing somewhere.</p>

<h2>Amoeba Sisters videos and other ways I kept learning</h2>
<p>Her class ended in May, but my curiosity kept going.</p>
<p>I watched Amoeba Sisters videos and science documentaries until they played in the background of my afternoons. Since then I have taken every science class I could fit into my schedule, and the summer before my senior year I spent six weeks studying melanoma in a cancer research lab at UAMS.</p>

<h2>From biology class to science art</h2>
<p>Years later, I noticed that a lot of my classmates saw science very differently than I did.</p>
<p>To them, biology and chemistry were a dragon to fight every semester. I understood why. Once biology moves inside the cell, it can feel like a list of words to memorize. That is why I started <a href="exhibit.html">painting the cell cycle</a>, protein synthesis and cancer cells, each with a short title card that explains what is happening. Ms. Butler showed me that science has its own beauty, the way Monet's water lilies do. Petri Palette is my way of passing that on.</p>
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
<p>Ask a room of high school students whether biology is hard, and plenty of hands go up.</p>
<p>A lot of my friends feel that way. Some of them decided years ago that science was for other people, people who were smarter or more naturally gifted. I know the feeling, because I had it once. When I was younger I thought science might not be for me because I didn't feel smart enough.</p>

<h2>Is biology hard, or does it just feel that way?</h2>
<p>Biology starts out friendly.</p>
<p>In elementary school it is the water cycle, animal groups and the parts of a flower. You can see all of it. Then the subject shrinks down to the microscopic level, to chromosomes, enzymes and proteins nobody in the room has ever seen. At that point a lot of students stop seeing biology as something that happens in the real world. They start treating it as a list of words to memorize for the test.</p>
<p>Memorizing words you can't picture is hard. That's the part of biology that turns people away, and it says very little about whether they could understand the science.</p>

<h2>Why is biology so hard once it reaches the cell?</h2>
<p>Researchers have watched this happen for years.</p>
<p>A review of twelve years of studies found that students' interest in science and technology falls as they move up through school.{c3} That slide lines up with the years when science moves from things students can observe to processes they can only imagine. When I talk to classmates, they describe biology and chemistry as a dragon they have to fight every semester. Many of them dread the class before it even starts.</p>

<h2>Is biology hard in high school? What the national numbers say</h2>
<p>The 2024 Nation's Report Card tested eighth grade science for the first time since the pandemic.</p>
<ul>
  <li><strong>Below NAEP Basic:</strong> 38% of eighth graders, up from 33% in 2019.{c1}</li>
  <li><strong>Enjoy science activities:</strong> 52% in 2019, 42% in 2024.{c2}</li>
  <li><strong>Interested in what they learn in science class:</strong> 47% in 2019, 39% in 2024.{c2}</li>
</ul>
<p>Those students are starting high school now. Many of them will walk into biology already sure it isn't for them.</p>

<h2>Girls in STEM and the students who rule themselves out</h2>
<p>Some students give up on science before they even try it.</p>
<p>They hear, in small ways, that science belongs to someone else. It might be about being a girl, about where they come from or about a belief that they aren't smart enough. The 2024 results showed girls' science scores falling 5 points since 2019, compared with 3 points for boys.{c2} I care about this one personally. I want the next girl who loves to draw to know she is smart enough to be a scientist too.</p>

<h2>Why is science important if you don't plan to be a scientist?</h2>
<p>Science belongs to everybody.</p>
<p>It explains how your body fights an infection, why a medicine works and what a doctor means by a diagnosis. You don't need to work in a lab for that to matter. I hope students who feel shut out of science can see that it was never up on a pedestal to begin with.</p>

<h2>How to study biology with pictures</h2>
<p>Here is what helped me, and what I built Petri Palette around.</p>
<p>When I study a process, I try to see it. I picture interphase as a stringy ball of yarn and prophase as loose, floating X shapes. Scientists think this way too. A 2011 paper in the journal Science argued that drawing belongs in science class beside reading and writing, because scientists explain their ideas with pictures.{c4}</p>
<ul>
  <li><strong>Draw the process:</strong> sketch each stage, even badly, before you memorize its name.</li>
  <li><strong>Give it a feeling:</strong> decide what each stage looks like in motion. Bouncy, pinched, tangled.</li>
  <li><strong>Write a title card:</strong> explain each stage in two or three plain sentences, the way a museum label would.</li>
</ul>
<p>My paintings are there for the same reason. Each one shows a stage of a cell's life at a size you can study, with a title card beside it, so the words on the page finally have a picture to go with them.</p>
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
<p>Every painting in my exhibit starts the same way.</p>
<p>I start with a feeling. Before I mix a single color, I try to sense what a stage of a cell's life would feel like if you could watch it happen. Then I paint that, and I write a short card that explains the science. If you have a cell project coming up for class, here is how I work, plus a few ideas you can borrow.</p>

<h2>Cell project ideas that start with a feeling</h2>
<p>The textbook diagram is a good starting point, but it rarely sticks.</p>
<p>Diagrams are built to label parts. A project can do something a diagram can't: show what the process is like. So before you choose materials, write one or two words for the mood of your cell or stage. A nucleus coming apart is loose and floaty. A cell about to split is pinched. Those words will guide every choice you make after that, from color to texture to layout.</p>

<h2>What is interphase? Painting a ball of yarn</h2>
<p>Interphase is a good place to start.</p>
<p>Interphase is the long stretch before a cell divides, when it grows and copies its DNA. The chromosomes are loose and tangled at this point, so no single one stands out. When I thought about it, I pictured a ball of yarn that had come unwound, stringy and jumbled. So my interphase painting has a dark green nucleus full of tangled yellow and red strands, with two small blue centrosomes above it. You can see it in <a href="exhibit.html#interphase">my exhibit</a>.</p>

<h2>The stages of mitosis, one painting at a time</h2>
<p>Mitosis is how one cell becomes two.</p>
<p>After interphase come prophase, metaphase, anaphase and telophase. In my notes each stage reads like a stage direction: interphase is stringy and jumbled, prophase is loose and floaty, anaphase is bouncy, telophase is pinched. In prophase the copied chromosomes coil up tight enough to see, so I painted them as small X shapes floating free, with a dashed line where the nucleus is breaking apart. That one is <a href="exhibit.html#prophase">in my exhibit</a> too.</p>
<p>Human cells carry 46 chromosomes. I paint only a handful, because a crowded painting is as hard to read as a crowded diagram. Leaving things out on purpose makes a science project easier to read.</p>

<h2>How to draw a cell people can read</h2>
<p>A cell drawing works when someone can tell what is happening at a glance.</p>
<ul>
  <li><strong>Pick one moment:</strong> show a single stage or event instead of the whole cell at once.</li>
  <li><strong>Use fewer parts:</strong> draw only the pieces that matter for that moment.</li>
  <li><strong>Let color do the labeling:</strong> give each structure its own color and keep it the same across every drawing.</li>
  <li><strong>Add a title card:</strong> two or three plain sentences on what is happening and one thing to look for.</li>
</ul>

<h2>Animal cell project ideas you can borrow</h2>
<p>Here are a few ideas that come from my own series.</p>
<ul>
  <li><strong>A stage-by-stage series:</strong> one small canvas for each stage of mitosis, hung in order like a comic strip.</li>
  <li><strong>A cell through goggles:</strong> paint a pair of lab goggles and fill the lenses with what a scientist might see. My first one shows cancer cells as hundreds of dots in every size, packed in with no pattern.</li>
  <li><strong>The path of a protein:</strong> follow a gene from DNA to RNA to the Golgi apparatus, which packages the finished protein.</li>
  <li><strong>A museum wall:</strong> frame your work and write a museum label for each piece, then let classmates walk through it.</li>
</ul>

<h2>Science art has a long history</h2>
<p>Painting cells may sound unusual, but scientists have done it for centuries.</p>
<p>Before cameras could see through a microscope, scientists drew what they saw by hand. Robert Hooke sketched cork cells in 1665, and Walther Flemming drew cell division in 1882. Artists today paint cells, neurons and proteins too, and I gathered some of my favorites on <a href="artists.html">my artists page</a>. When you turn a cell into art for a class project, you join a very old tradition.</p>
""",
    },
]

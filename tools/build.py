"""Generate the static pages of the XSteer @ RSS 2027 workshop site."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
SHORT = "XSteer @ RSS 2027"
TITLE = "Beyond Memorized Habits: Diagnosing Steerability in Robot Manipulation"
BENCH = "https://xsteerbench.github.io/"

NAV = [("index.html", "About"), ("competition.html", "Competition"),
       ("program.html", "Program"), ("cfp.html", "Call for Papers"),
       ("speakers.html", "Invited Speakers"), ("organizers.html", "Organizers")]

HEAD = """<!-- FlatFy Theme - Andrea Galanti /-->
<!doctype html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{desc}">
    <title>{title}</title>
    <link rel="icon" href="photo/logo.svg">

    <link href="css/bootstrap.min.css" rel="stylesheet">
    <link href="font-awesome/css/font-awesome.min.css" rel="stylesheet">
    <link href='https://fonts.googleapis.com/css?family=Lato:100,300,400,700,900' rel='stylesheet' type='text/css'>
    <link href='https://fonts.googleapis.com/css?family=Arvo:400,700' rel='stylesheet' type='text/css'>
    <link href="css/general.css" rel="stylesheet">
    <link href="css/custom.css" rel="stylesheet">
    <link href="css/style.css" rel="stylesheet">
    <link href="css/animate.css" rel="stylesheet">
    <link href="css/site.css" rel="stylesheet">
    <script src="js/modernizr-2.8.3.min.js"></script>
</head>

<body id="home">
"""

HERO = f"""
    <!-- Preloader -->
    <div id="preloader">
        <div id="status"></div>
    </div>

    <!-- FullScreen Hero -->
    <div class="intro-header">
        <div class="col-xs-12 text-center abcen1">
            <h1 class="h1_home wow fadeIn" data-wow-delay="0.4s" style="text-shadow: 0px 8px 4px black, 0 0 25px black;font-weight: 400; max-width: 86%; margin: 0 auto; margin-top: 12vh;">
                <span style="font-size: 0.4em; display: block; margin-bottom: 10px;">RSS 2027 Workshop</span>
                <span style="font-size: 0.7em;">{TITLE}</span>
            </h1>
            <br>
            <h3 class="h3_home wow fadeIn" data-wow-delay="0.6s" style="text-shadow: 0px 8px 4px black, 0 0 25px black;font-weight: 600">
                <a style="color:white;text-shadow: 0px 8px 4px black, 0 0 25px black" href="#about">
                    <span style="display:inline-block; margin-bottom:16px;">Time:&nbsp;<b>TBD</b></span><br>
                    Room:&nbsp;<b>TBD</b>
                </a>
            </h3>
        </div>
        <div class="col-xs-12 text-center abcen wow fadeIn">
            <div class="button_down">
                <a class="imgcircle wow bounceInUp" data-wow-duration="1.5s" href="#about"> <img class="img_scroll" src="img/icon/circle.png" alt=""> </a>
            </div>
        </div>
    </div>
"""


def nav(active):
    items = "\n".join(
        f'                        <li class="menuItem{" active" if href == active else ""}" style="padding: 0 10px;"><a href="{href}">{label}</a></li>'
        for href, label in NAV)
    return f"""
    <!-- NavBar-->
    <nav class="navbar-default" role="navigation">
        <div class="container" style="width: 1600px;">
            <div class="navbar-header" style="display: flex; align-items: center;">
                <button type="button" class="navbar-toggle" data-toggle="collapse" data-target=".navbar-ex1-collapse">
                    <span class="sr-only">Toggle navigation</span>
                    <span class="icon-bar"></span><span class="icon-bar"></span><span class="icon-bar"></span>
                </button>
                <a class="navbar-brand" style="font-size:20px; display: flex; align-items: center; margin-right: 25px;" href="index.html">
                    <img src="photo/logo.svg" style="height: 38px; margin-right: 10px;" alt="XSteer Logo">
                    XSteer@RSS 2027
                </a>
                <div class="collapse navbar-collapse navbar-ex1-collapse" style="display: flex !important;">
                    <ul class="nav navbar-nav" style="display: flex; flex-direction: row;">
{items}
                    </ul>
                </div>
            </div>
        </div>
    </nav>
"""


FOOT = f"""
    <footer class="site-footer">
        <div class="footer-title">{SHORT}</div>
        <div class="footer-sub">{TITLE}</div>
        <div class="footer-meta">RSS 2027 Workshop &middot; Date TBD &middot; &copy; 2027</div>
    </footer>

    <script src="js/jquery-1.10.2.js"></script>
    <script src="js/bootstrap.js"></script>
    <script src="js/script.js"></script>
    <script src="js/stickUp.min.js"></script>
    <script type="text/javascript">
        jQuery(function($) {{ $(document).ready(function() {{ $('.navbar-default').stickUp(); }}); }});
    </script>
    <script src="js/wow.min.js"></script>
    <script>new WOW().init();</script>
</body>
</html>
"""


def page(fname, label, body, hero=False, wrap_cls=""):
    title = f"{SHORT}" if hero else f"{label} — {SHORT}"
    desc = f"RSS 2027 Workshop — {TITLE}" if hero else f"{label} — {SHORT}"
    sec_id = ' id="about"' if hero else ""
    html = (HEAD.format(title=title, desc=desc)
            + (HERO if hero else "")
            + nav(fname)
            + f"""
    <!-- Content -->
    <div{sec_id} class="page-section">
        <div class="wrap{(' ' + wrap_cls) if wrap_cls else ''} wow fadeInUp">
{body}
        </div>
    </div>
""" + FOOT)
    (OUT / fname).write_text(html)


# ---------------------------------------------------------------- About
about = f"""            <h3 class="section-heading">About the Workshop</h3>
            <p class="lead-intro">Steerability, the ability of a robot policy to turn the guidance it receives into the behavior that guidance asks for, is essential for deploying robots in the open world, where no training set can anticipate every task. Guidance may come from a person or from an agent, and it can <b>tell</b> a robot what to do, <b>show</b> it how, or <b>let it try</b> and learn from its own attempts.</p>

            <p>With the rapid progress of foundation models and reasoning agents, robot policies increasingly accept guidance beyond a single task instruction, such as step-by-step language, marks drawn on the image, human demonstrations, and feedback on their own failures. Hierarchical systems and agentic frameworks built on such guidance have achieved surprisingly strong results. Yet whether a policy actually follows the guidance it receives has not been systematically evaluated, and the community still lacks a shared view of which form of guidance suits which task and how policies should be trained to follow it.</p>

            <p>The workshop aims to draw a broad community in robot manipulation, from researchers who guide robots through language, human demonstrations, or the robot&rsquo;s own experience, to those who build end-to-end policies, hierarchical systems, and frontier agents acting through different harnesses. To bring them together, we will host the <a href="competition.html"><b>XSteer Competition</b></a> on <a href="{BENCH}" target="_blank"><b>XSteer</b></a>, a benchmark that evaluates how well these systems follow guidance across single-arm, bimanual, mobile, humanoid, and dexterous-hand embodiments. Following how people teach, by telling, showing, and letting the learner try, XSteer evaluates whether a system can be steered and which forms of guidance it favors.</p>

            <p>Rather than a sequence of talks, the half-day workshop uses competition results, submitted methods, and representative cases where a policy follows or ignores its guidance as shared evidence for discussion. It combines invited talks, a competition forum, contributed spotlights and posters, a <b>live steering session</b> in which attendees steer a policy themselves, and a closing panel on how steerable robots should be evaluated and built.</p>

            <h3 class="section-heading">Core Questions</h3>
            <ul>
                <li>Does task success show that a policy actually follows its guidance, or only that it fell back on a memorized habit?</li>
                <li>Which form of guidance, telling, showing, or trying, suits which task and capability?</li>
                <li>How should policies, hierarchical systems, and agents be trained to follow guidance?</li>
                <li>How should steerability be evaluated beyond task success?</li>
            </ul>"""
page("index.html", "About", about, hero=True)

# ---------------------------------------------------------------- Competition
comp = f"""            <div class="page-head-block">
                <h2 class="page-head">XSteer Competition</h2>
            </div>

            <h3 class="section-heading">Overview</h3>
            <p>The XSteer Competition is the central component of our workshop at RSS 2027. It asks a simple question that task success alone cannot answer: <b>does a robot policy follow the guidance it receives?</b></p>
            <p>The competition is built on <a href="{BENCH}" target="_blank"><b>XSteer</b></a>, a benchmark for robot policy steerability. XSteer steers a policy the way people teach one another, and turns each way into a track. Every task is designed around the capabilities that steering requires and breaks the policy&rsquo;s training habit, so a success must come from the guidance rather than the training prior alone.</p>

            <div class="track-grid">
                <div class="track-card">
                    <h4>Instruct &middot; by telling</h4>
                    <p>Step-by-step language instructions and visual primitives, such as boxes, points, and traces, drawn on the image.</p>
                </div>
                <div class="track-card">
                    <h4>Imitate &middot; by showing</h4>
                    <p>A human-hand demonstration video, recorded in a different layout from the one the robot faces.</p>
                </div>
                <div class="track-card">
                    <h4>Iterate &middot; by trying</h4>
                    <p>The memory of the policy&rsquo;s own failed attempts, fed back so it can correct itself on the next try.</p>
                </div>
            </div>

            <p>Tasks span single-arm, bimanual, mobile, humanoid, and dexterous-hand embodiments. End-to-end policies, hierarchical systems, and frontier agents are all evaluated under one protocol, so teams may compete with any kind of system.</p>

            <div class="res-cards res-3">
                <a class="res-card" href="{BENCH}" target="_blank" rel="noopener">
                    <span class="res-card-label">Benchmark</span>
                    <span class="res-card-value"><i class="fa fa-globe"></i>&nbsp;xsteerbench.github.io</span>
                </a>
                <a class="res-card" href="https://github.com/CoCoMatrix/XSteer" target="_blank" rel="noopener">
                    <span class="res-card-label">Code</span>
                    <span class="res-card-value"><i class="fa fa-github"></i>&nbsp;CoCoMatrix/XSteer</span>
                </a>
                <a class="res-card" href="https://huggingface.co/datasets/COCOMatrix/XSteer" target="_blank" rel="noopener">
                    <span class="res-card-label">Data</span>
                    <span class="res-card-value"><span class="res-hf">🤗</span>&nbsp;COCOMatrix/XSteer</span>
                </a>
            </div>

            <h3 class="section-heading">Evaluation</h3>
            <p>Beyond overall success, the competition reports how each submission responds to each form of guidance and on which capabilities it succeeds or fails, so that teams and attendees can ask not only which method scores best, but why policies differ in what guidance they favor. Detailed rules, submission format, and evaluation protocol will be announced on this page.</p>

            <h3 class="section-heading">Finalists and Workshop Participation</h3>
            <p>The top teams will be invited to present their approaches at the workshop&rsquo;s Competition Forum, followed by a moderated comparison of how their policies respond to each form of guidance. Finalists will also join the closing panel with the invited speakers.</p>

            <h3 class="section-heading">Important Dates</h3>
            <ul>
                <li><b>Registration opens:</b> TBD</li>
                <li><b>Submission deadline:</b> TBD</li>
                <li><b>Final results:</b> TBD</li>
                <li><b>Workshop day @ RSS 2027:</b> TBD</li>
            </ul>"""
page("competition.html", "Competition", comp)

# ---------------------------------------------------------------- CfP
cfp = f"""            <div class="page-head-block">
                <h2 class="page-head">Call for Papers</h2>
            </div>
            <p class="lead-intro">Our workshop at RSS 2027 invites submissions on how robot policies can be steered, and on how steerability should be evaluated and improved. We welcome new, preliminary, and in-progress work, as well as negative results and real-robot studies.</p>

            <h3 class="section-heading">Topics of Interest</h3>
            <p>Relevant topics include, but are <b>not limited to</b>:</p>
            <ul>
                <li>Steering robot policies with language, step-by-step instructions, and visual prompts</li>
                <li>Learning from human demonstrations and cross-embodiment imitation</li>
                <li>Learning from the robot&rsquo;s own attempts, feedback, and failure memory</li>
                <li>Vision-language-action models and their instruction following</li>
                <li>Hierarchical systems and agentic frameworks for manipulation</li>
                <li>Benchmarks and metrics for steerability beyond task success</li>
                <li>Diagnosing when policies fall back on memorized habits</li>
                <li>Steerability across single-arm, bimanual, mobile, humanoid, and dexterous robots</li>
                <li>Negative results and real-robot studies of steering</li>
                <li>Findings and methods arising from the XSteer Competition</li>
            </ul>
            <p>Participation in the <a href="competition.html">XSteer Competition</a> is encouraged but not required for paper submission.</p>

            <h3 class="section-heading">Submission and Review</h3>
            <p>Submission format, template, and submission portal will be announced soon. The workshop will not have archival proceedings. Accepted papers will be presented in the poster session, and a small number will be selected for contributed spotlight talks.</p>

            <h3 class="section-heading">Important Dates</h3>
            <ul>
                <li><b>Paper submission deadline:</b> TBD</li>
                <li><b>Decisions &amp; spotlight notifications:</b> TBD</li>
                <li><b>Camera-ready posters &amp; slides:</b> TBD</li>
                <li><b>Workshop day @ RSS 2027:</b> TBD</li>
            </ul>"""
page("cfp.html", "Call for Papers", cfp)

# ---------------------------------------------------------------- Program
program = """            <div class="page-head-block">
                <h2 class="page-head">Program</h2>
            </div>
            <p class="lead-intro">The detailed program is <b>TBD</b> and will be posted here closer to the workshop.</p>"""
page("program.html", "Program", program)

# ---------------------------------------------------------------- Speakers
speakers = """            <div class="page-head-block">
                <h2 class="page-head">Invited Speakers</h2>
            </div>
            <p class="lead-intro">Invited speakers are <b>TBD</b> and will be announced soon.</p>"""
page("speakers.html", "Invited Speakers", speakers)

# ---------------------------------------------------------------- Organizers
ORGS = [
    ("Mengdi Xu", "mengdixu.jpg", "https://mxu34.github.io/", "Tsinghua University"),
    ("Weikang Wan", "weikangwan.jpg", "https://wkwan7.github.io/", "UC San Diego"),
    ("Weiyu Liu", "weiyuliu.jpg", "https://weiyuliu.com/", "National University of Singapore"),
    ("Xiu-Shen Wei", "xiushenwei.jpg", "http://www.weixiushen.com/", "Southeast University"),
    ("Yuxiang Gao", "yuxianggao.jpg", "https://yuxianggao.com/", "COCO Matrix"),
    ("He-Yang Xu", "heyangxu.jpg", None, "Southeast University"),
    ("Henrik I. Christensen", "henrikchristensen.jpg", "http://www.hichristensen.com/", "UC San Diego"),
]
cards = []
for name, img, url, aff in ORGS:
    if img:
        pic = f'<img src="photo/organizers/{img}" alt="{name}">'
    else:
        initials = "".join(w[0] for w in name.replace("-", " ").split()[:2])
        pic = f'<div class="photo-placeholder">{initials}</div>'
    nm = (f'<a href="{url}" target="_blank" rel="noopener noreferrer">{name}</a>' if url else name)
    cards.append(f"""                <div class="person">
                    {pic}
                    <p class="name">{nm}</p>
                    <p class="affil">{aff}</p>
                </div>""")
orgs = """            <div class="page-head-block">
                <h2 class="page-head">Organizers</h2>
            </div>
            <div class="people-grid">
""" + "\n".join(cards) + """
            </div>"""
page("organizers.html", "Organizers", orgs, wrap_cls="people-wrap")
print("ok")

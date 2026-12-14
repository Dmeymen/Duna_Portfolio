import streamlit as st
import base64
import textwrap
from pathlib import Path

st.set_page_config(
    page_title="Portfolio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for beige and white aesthetic with dark brown text
st.markdown("""
<style>
    :root {
        --color-background: #F7FAF6;
        --color-text: #25382B;
        --color-primary: #2F6B45;
        --color-accent: #99ff99;
        --color-accent-border: #A8C99A;
        --color-shadow-black: rgba(37, 56, 43, 0.4);
        --color-shadow-black-strong: rgba(37, 56, 43, 0.5);
        --color-primary-06: rgba(47, 107, 69, 0.06);
        --color-primary-12: rgba(47, 107, 69, 0.12);
        --color-primary-15: rgba(47, 107, 69, 0.15);
        --color-primary-22: rgba(47, 107, 69, 0.22);
        --color-primary-30: rgba(47, 107, 69, 0.3);
        --color-primary-35: rgba(47, 107, 69, 0.35);
        --color-primary-45: rgba(47, 107, 69, 0.45);
        --color-primary-50: rgba(47, 107, 69, 0.5);
        --color-primary-55: rgba(47, 107, 69, 0.55);
        --color-primary-60: rgba(47, 107, 69, 0.6);
        --color-primary-70: rgba(47, 107, 69, 0.7);
        --color-primary-75: rgba(47, 107, 69, 0.75);
        --color-primary-90: rgba(47, 107, 69, 0.9);
        --color-text-14: rgba(248, 251, 247, 0.14);
        --color-shadow-muted: rgba(67, 94, 71, 0.14);
        --color-shadow-warm: rgba(37, 71, 45, 0.25);
    }

    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    body {
        background: var(--color-background);
        color: var(--color-text);
        font-family: Arial, monospace;
        line-height: 1.6;
    }

    .main {
        background-color: var(--color-background);
    }

    [data-testid="stMainBlockContainer"] {
        padding-top: 1rem !important;
    }

    .navbar {
        background: linear-gradient(90deg, var(--color-background) 0%, var(--color-primary) 100%);
        padding: 1rem 1rem;
        box-shadow: 0 2px 10px var(--color-shadow-black);
    }

    .hero-section {
        background: linear-gradient(135deg, var(--color-background) 0%, var(--color-primary) 100%);
        padding: 2rem 1rem;
        text-align: center;
        border-radius: 10px;
        margin-bottom: 3rem;
        box-shadow: 0 10px 30px var(--color-shadow-black);
    }

    .hero-section h1 {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: var(--color-text);
        text-shadow: 2px 2px 5px var(--color-shadow-black-strong);
    }

    .hero-section p {
        font-size: 1.3rem;
        opacity: 0.95;
        margin-bottom: 1.5rem;
    }

    .social-links {
        display: flex;
        justify-content: center;
        gap: 1.5rem;
        column-gap: 10rem;
        margin-top: 2.3rem;
        margin-bottom: 1.5rem;
        flex-wrap: wrap;
    }

    .social-btn {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.75rem 1.5rem;
        background-color: var(--color-accent-border);
        color: var(--color-text);
        text-decoration: none;
        border-radius: 5px;
        transition: all 0.3s ease;
        border: 2px solid var(--color-primary);
        font-weight: 500;
    }

    .social-btn:hover {
        background-color: var(--color-accent);
        border-color: var(--color-accent-border);
        transform: translateY(-5px);
        box-shadow: 0 5px 15px var(--color-accent);
    }

    .social-icon-btn {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 50px;
        height: 50px;
        background-color: var(--color-primary);
        border-radius: 8px;
        transition: all 0.3s ease;
        border: 2px solid var(--color-primary);
        cursor: pointer;
        text-decoration: none;
    }

    .social-icon-btn img {
        width: 28px;
        height: 28px;
        display: block;
    }

    .social-icon-btn:hover {
        background-color: var(--color-accent);
        border-color: var(--color-accent-border);
        transform: translateY(-5px);
        box-shadow: 0 5px 15px var(--color-accent);
    }

    /* Style Streamlit download button to match .social-btn */
    [data-testid="stDownloadButton"] > button,
    [data-testid="stDownloadButton"] button {
        display: inline-flex !important;
        align-items: center !important;
        gap: 0.5rem !important;
        padding: 0.75rem 1.5rem !important;
        background-color: var(--color-accent-border) !important;
        color: var(--color-text) !important;
        text-decoration: none !important;
        border-radius: 5px !important;
        transition: all 0.3s ease !important;
        border: 2px solid var(--color-primary) !important;
        font-weight: 500 !important;
        box-shadow: none !important;
    }

    [data-testid="stDownloadButton"] > button:hover,
    [data-testid="stDownloadButton"] button:hover {
        background-color: var(--color-accent) !important;
        border-color: var(--color-accent-border) !important;
        transform: translateY(-5px) !important;
        box-shadow: 0 5px 15px var(--color-accent) !important;
        cursor: pointer !important;
    }

    [data-testid="stTabs"] [role="tablist"] {
        gap: 0.35rem;
        border-bottom: 1px solid var(--color-primary-45);
    }

    [data-testid="stTabs"] [data-baseweb="tab-highlight"],
    [data-testid="stTabs"] [data-baseweb="tab-border"],
    [data-testid="stTabs"] .react-aria-SelectionIndicator {
        display: none !important;
    }

    [data-testid="stTabs"] [role="tab"] {
        background: transparent;
        color: var(--color-text);
        border: 1px solid var(--color-primary-70);
        border-radius: 999px;
        padding: 0.75rem 1rem;
        min-height: 2.4rem;
        line-height: 1.2;
        transition: background-color 0.2s ease, color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease;
    }

    [data-testid="stTabs"] [role="tab"]:hover {
        background: var(--color-primary-12);
        box-shadow: 0 0 0 1px var(--color-primary-30);
        transform: translateY(-1px);
    }

    [data-testid="stTabs"] [role="tab"][aria-selected="true"] {
        background: var(--color-primary);
        box-shadow: 0 0 0 1px var(--color-text-14);
    }

    .section-title {
        color: var(--color-text);
        font-size: 2rem;
        font-weight: 700;
        margin: 3rem 0 3rem 0;
        padding-bottom: 1rem;
    }

    .project-card {
        background: var(--color-background);
        border-radius: 10px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 15px var(--color-primary);
        transition: all 0.3s ease;
    }

    .project-card:hover {
        box-shadow: 0 8px 25px var(--color-primary);
        transform: translateY(-5px);
    }

    .project-card h3 {
        color: var(--color-text);
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
    }

    .project-card .tags {
        margin-top: 1rem;
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-bottom: 1rem;
    }

    .tag {
        background-color: var(--color-background);
        color: var(--color-text);
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 500;
    }

    .skills-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin-bottom: 2rem;
    }

    .skill-category {
        background-color: var(--color-background);
        border-radius: 8px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px var(--color-text);
        border-top: 4px solid var(--color-primary);
    }

    .skill-category h4 {
        color: var(--color-primary);
        padding: 0.5rem 0.8rem;
        margin-bottom: 0.5rem;
        border-radius: 4px;
        font-size: 0.9rem;
    }

    .footer {
        background: linear-gradient(90deg, var(--color-background) 0%, var(--color-primary) 100%);
        color: var(--color-text);
        text-align: center;
        padding: 2rem;
        margin-top: 4rem;
        border-radius: 10px;
    }

    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--color-primary), transparent);
        margin: 2rem 0 3rem 0;
    }

    .contact-box {
        background: var(--color-background);
        border-radius: 10px;
        padding: 2rem;
        box-shadow: 0 4px 15px var(--color-text);
        border-left: 5px solid var(--color-primary);
        margin-top: 2rem;
    }

    .contact-box h3 {
        color: var(--color-text);
        margin-bottom: 1rem;
    }

    .contact-item {
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    .contact-item strong {
        color: var(--color-text);
        min-width: 100px;
    }

    html,
    body,
    .stApp,
    .main,
    [data-testid="stAppViewContainer"],
    [data-testid="stHeader"],
    [data-testid="stMain"],
    [data-testid="stVerticalBlock"] {
        background: var(--color-background) !important;
        background-color: var(--color-background) !important;
        color: var(--color-text);
    }

    .navbar,
    .hero-section,
    .footer {
        background: linear-gradient(90deg, var(--color-background) 0%, var(--color-primary) 100%) !important;
        box-shadow: 0 4px 20px var(--color-shadow-black);
    }

    .section-title {
        color: var(--color-text);
        border-bottom-color: var(--color-primary);
    }

    .project-card,
    .skill-category,
    .contact-box {
        background: var(--color-background) !important;
        color: var(--color-text);
        box-shadow: 0 4px 15px var(--color-shadow-muted);
        border-color: var(--color-primary);
    }

    .project-card h3,
    .skill-category h4,
    .contact-box h3,
    .contact-item strong,
    .contact-item a {
        color: var(--color-text);
    }

    .project-card p {
        color: var(--color-text);
    }

    .tag {
        background-color: var(--color-background);
        color: var(--color-text);
        border: 1px solid var(--color-primary);
    }

    .skill-item {
        background-color: var(--color-primary);
        color: var(--color-text);
    }

    .divider {
        background: linear-gradient(90deg, transparent, var(--color-primary), transparent);
    }

    /* Icon grid for languages & tools */
    .icon-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 2.2rem;
        margin: 1.5rem 0 2.5rem 0;
    }

    .icon-box {
        background-color: var(--color-background);
        border: 2px solid var(--color-primary);
        border-radius: 8px;
        aspect-ratio: 1 / 1;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 1.1rem;
        box-shadow: 0 4px 15px var(--color-shadow-warm);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .icon-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 20px var(--color-primary-35);
    }

    .icon-box img {
        width: 65%;
        height: 65%;
        object-fit: contain;
    }

    .profile-photo-wrap {
        display: flex;
        justify-content: center;
        margin-bottom: 1rem;
    }

    .profile-photo {
        width: 220px;
        height: 220px;
        border-radius: 50%;
        overflow: hidden;
        border: 4px solid var(--color-primary);
        box-shadow: 0 10px 24px var(--color-primary-35);
        background: var(--color-background);
    }

    .profile-photo img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }

    .profile-photo.placeholder {
        display: flex;
        align-items: center;
        justify-content: center;
        color: var(--color-text);
        font-weight: 700;
        text-align: center;
        padding: 1rem;
    }

    @media (max-width: 640px) {
        .icon-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] span:not([style*="color"]),
    [data-testid="stMarkdownContainer"] strong,
    [data-testid="stMarkdownContainer"] a,
    [data-testid="stMarkdownContainer"] summary,
    [data-testid="stMarkdownContainer"] h1,
    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] h4 {
        color: var(--color-text) !important;
    }

    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3 {
        text-shadow: 0 0 6px var(--color-primary-30);
    }

    /* Highlighted words */
    [data-testid="stMarkdownContainer"] span.accent-highlight {
        color: var(--color-primary) !important;
    }

    /* Light text on the selected tab */
    [data-testid="stTabs"] [role="tab"][aria-selected="true"] [data-testid="stMarkdownContainer"],
    [data-testid="stTabs"] [role="tab"][aria-selected="true"] [data-testid="stMarkdownContainer"] p {
        color: var(--color-background) !important;
    }

    [data-testid="stAlert"] {
        background-color: transparent !important;
        background: transparent !important;
        border: 1px solid var(--color-primary-75);
        border-radius: 8px;
        box-shadow: 0 0 18px var(--color-primary-35), 0 0 40px var(--color-primary-15), inset 0 0 20px var(--color-primary-06);
        transition: box-shadow 0.3s ease;
    }

    [data-testid="stAlert"]:hover {
        box-shadow: 0 0 22px var(--color-primary-50), 0 0 55px var(--color-primary-22), inset 0 0 24px var(--color-primary-12);
    }

    [data-testid="stAlert"] > div {
        background: transparent !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] div {
        color: var(--color-text) !important;
    }
</style>
""", unsafe_allow_html=True)


def render_profile_photo(image_path: str = "assets/profile.jpg", size: int = 220) -> None:
    path = Path(image_path)
    if path.exists():
        image_type = "jpeg" if path.suffix.lower() in {".jpg", ".jpeg"} else path.suffix.lower().lstrip(".") or "png"
        image_b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
        st.markdown(
            f"""
            <div class="profile-photo-wrap">
                <div class="profile-photo" style="width:{size}px; height:{size}px;">
                    <img src="data:image/{image_type};base64,{image_b64}" alt="Profile photo" />
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="profile-photo-wrap">
                <div class="profile-photo placeholder" style="width:{size}px; height:{size}px;">
                    Add<br>assets/profile.jpg
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_icon_box(image_path: str, alt_text: str) -> str:
    path = Path(image_path)
    if not path.exists():
        return f'<div class="icon-box"><span style="font-size:0.8rem; text-align:center;">{alt_text}</span></div>'

    mime_type = "image/svg+xml" if path.suffix.lower() == ".svg" else f"image/{path.suffix.lower().lstrip('.') or 'png'}"
    image_b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f'<div class="icon-box"><img src="data:{mime_type};base64,{image_b64}" alt="{alt_text}"></div>'

def render_icon_grid(items: list[tuple[str, str]]) -> None:
    html = '<div class="icon-grid">' + "".join(render_icon_box(path, label) for path, label in items) + "</div>"
    st.markdown(html, unsafe_allow_html=True)


def render_social_icons() -> None:
    social_items = [
        ("assets/github-logo.svg", "https://github.com/Dmeymen"),
        ("assets/linkedin-logo.svg", "https://www.linkedin.com/in/dunameyamendoza"),
        ("assets/x-logo.svg", "https://x.com/Cynmeya_27"),
        ("assets/gmail-logo.svg", "mailto:dmeyamendoza@gmail.com"),   
    ]

    html = '<div class="social-links">'
    for icon_path, link in social_items:
        path = Path(icon_path)
        if path.exists():
            image_b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
            html += f'<a href="{link}" class="social-icon-btn" target="_blank"><img src="data:image/svg+xml;base64,{image_b64}" alt="Social icon"/></a>'
        else:
            html += f'<a href="{link}" class="social-icon-btn" target="_blank">•</a>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)


# Social Media Links at the top of the page
render_social_icons()

about_tab, projects_tab, certs_tab = st.tabs(["About / Skills", "Projects", "Certificates"])

with about_tab:
    # About section
    st.markdown('<h2 class="section-title">Hi, I\'m <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Duna!</span></h2>', unsafe_allow_html=True)
    col1, col2 = st.columns([1.5, 1])

    with col1:
        st.markdown(
            textwrap.dedent(
                """
                <div style="padding-top: 2.5rem;">
                <p>
                    <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Curious</span> by nature.
                    <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Trained</span> in science.
                    <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Inspired</span> by art.
                </p>
                <p>
                Hi Everyone! I'm Duna Meya from Barcelona.<br>
                I'm a junior engineer pursuing a bachelor's degree in AI & Data Science engineering at LaSalle Campus University Ramon Llull.<br>
                I'm curious about technological innovation, and I enjoy exploring the intersection of science, art, and technology.<br>
                My passion lies in creating solutions that are not only functional but also new and efficient.
                </p>
                <div style="margin-top: 1rem;">
                </div>

                """
            ),
            unsafe_allow_html=True
        )
        st.info(
            "Additional information:\n\n"
            "🐸 **Location**: Barcelona, Spain\n\n"
            "🥝 **Education**: Bachelor's degree in AI & Data Science engineering at LaSalle Campus University Ramon Llull\n\n"
            "🪴 **Interest**: Sketching, Travelling, Graphic Design, Space"
        )

    pdf_path = Path("assets/CV_Duna.pdf")
    if pdf_path.exists():
        st.download_button(
            label="Download my CV",
            data=pdf_path.read_bytes(),
            file_name="CV_Duna.pdf",
            mime="application/pdf",
        )
    else:
        st.write("CV not found: assets/CV_Duna.pdf")

    with col2:
        render_profile_photo()
        rain_path = Path("assets/duna-trees.gif")
        rain_b64 = base64.b64encode(rain_path.read_bytes()).decode("ascii")
        st.markdown(
            f'<div style="display:flex; justify-content:center;">'
            f'<img src="data:image/gif;base64,{rain_b64}" alt="Animated rain" '
            'style="width:100%; max-width:220px; height:auto; image-rendering:pixelated;">'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # Skills Section
    st.markdown('<h2 class="section-title">Professional <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Skills</span></h2>', unsafe_allow_html=True)
    icon_col, frog_col = st.columns([3, 1])
    with icon_col:
        render_icon_grid([
            ("assets/c.svg", "C"),
            ("assets/java.svg", "Java"),
            ("assets/mysql-icon.svg", "MySQL"),
            ("assets/python.svg", "Python"),
            ("assets/tensorflow.svg", "TensorFlow"),
            ("assets/pandas.svg", "Pandas"),
            ("assets/docker.svg", "Docker"),
        ])
    with frog_col:
        frog_path = Path("assets/frog-transparent-cropped.gif")
        frog_b64 = base64.b64encode(frog_path.read_bytes()).decode("ascii")
        st.markdown(
            f'<div style="display:flex; justify-content:center;">'
            f'<img src="data:image/gif;base64,{frog_b64}" alt="Animated frog" '
            'style="width:50%; max-width:200px; height:auto; image-rendering:pixelated;">'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown('<h2 class="section-title"><span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Tools</span> I Use</h2>', unsafe_allow_html=True)
    
    render_icon_grid([
        ("assets/intellij-idea.svg", "IntelliJ IDEA"),
        ("assets/clion.svg", "CLion"),
        ("assets/datagrip.svg", "DataGrip"),
        ("assets/pycharm.svg", "PyCharm"),
        ("assets/visual-studio-code.svg", "VS Code"),
        ("assets/zed.svg", "Zed"),
    ])
    

with projects_tab:
    # Project Section
    st.markdown('<h2 class="section-title">Featured Projects</h2>', unsafe_allow_html=True)

    projects = [
        {
            "title": "Operating Systems - The Cytadel",
            "description": "A distributed application in C where independent nodes communicate, trade and negotiate without a central server. Each node routes messages and files to others over multiple hops.",
            "details": '''
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> C, POSIX Threads, TCP/IP Sockets, Binary I/O, IPC, Makefile, MD5 verification.</p>
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>What I did:</span></p>
                <ul class="fancy-list">
                    <li>Built the Maester main process and its command terminal, using only low-level read() and write() calls (no printf or scanf).</li>
                    <li>Implemented multi-hop routing and a custom file transfer protocol with checksum and MD5 integrity checks.</li>
                    <li>Coordinated concurrent Envoy subprocesses and handled timeouts, disconnects, CTRL+C and memory cleanup.</li>
                </ul>
            ''',
            "tags": ["C", "POSIX Threads", "IPC"],
            "link": "https://github.com/Dmeymen/TheCytadel"
        },
        {
            "title": "Object-Oriented Programming - Nude Eye Project",
            "description": "A console-based eyewear marketplace in Java where users register, search products, manage a cart and check out. It follows a layered architecture designed to be extended.",
            "details": '''
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> Java, JSON, CSV, UML class diagrams, JavaDoc, GRASP principles.</p>
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>What I did:</span></p>
                <ul class="fancy-list">
                    <li>Aided in the design and implementation of the UML class diagram with separate presentation, business logic and persistence layers.</li>
                    <li>Stored products, suppliers and clients in JSON and sales history in CSV, with startup file validation.</li>
                    <li>Extended the design with inheritance and polymorphism for new product types, customer tiers and VAT rules.</li>
                </ul>
            ''',
            "tags": ["Java", "JSON", "UML", "Layered Architecture"],
            "link": "https://github.com/Dmeymen/Nude_Eye_Project"
        },
        {
            "title": "Retrieval-Augmented Generation - LSDatasheet Chat",
            "description": "A local app that answers questions about PDF datasheets in English, Spanish or Catalan, citing the document and page behind each answer.",
            "details": '''
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> Python, Streamlit, Ollama, ChromaDB, PyPDF, PyMuPDF, Tesseract OCR, bge-m3, BM25, Sentence Transformers.</p>
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>What I did:</span></p>
                <ul class="fancy-list">
                    <li>Built the PDF pipeline: text extraction, OCR fallback for scanned pages and sentence-aware chunking.</li>
                    <li>Helped set up local retrieval with ChromaDB, with optional BM25 hybrid search and cross-encoder re-ranking.</li>
                    <li>Generated answers with locally run models and provided benchmarks to evaluate retrieval and answer quality.</li>
                </ul>
            ''',
            "tags": ["Python", "Streamlit", "RAG", "Ollama", "ChromaDB"],
            "link": "https://github.com/Dmeymen/datasheet-rag-chat"
        },
        {
            "title": "Machine Learning - UraniaEr@vna - Galaxy Morphology Classification System",
            "description": "A pipeline that classifies galaxies into six morphological types from FITS images and predicts their redshift, deployed as a Streamlit app.",
            "details": '''
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> Python, TensorFlow, scikit-learn, Astropy, convolutional autoencoder, K-Means, Gradient Boosting, CNNs, Streamlit.</p>
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>What I did:</span></p>
                <ul class="fancy-list">
                    <li>Compressed 64x64 galaxy images with an autoencoder and combined them with CAS, Sérsic index and bulge-to-total features.</li>
                    <li>Created pseudo-labels with K-Means and rules, since the COSMOS data has no morphology labels. The classifier reproduces them with 0.95 accuracy (agreement with K-Means, not verified astronomical truth).</li>
                    <li>Built the web app with FITS upload, adjustable visualisation and PDF reports.</li>
                </ul>
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Limitation and lesson:</span> the redshift CNN performed poorly (MAE 1.459, R² -0.645), showing how hard it is to estimate photometric redshift from low-resolution, single-band images.</p>
            ''',
            "tags": ["Python", "Machine Learning", "Clustering", "Tensorflow", "Autoencoders", "UI"],
            "link": "https://github.com/pooprism12/uroniaerovna"
        }
    ]

    def strip_lines(text):
        """Remove all leading whitespace from every line so Markdown never
        mistakes indented HTML for a code block."""
        return "\n".join(line.strip() for line in text.strip().splitlines())

    for project in projects:
        tags_html = "".join([f'<span class="tag">{tech}</span>' for tech in project["tags"]])
        details_html = strip_lines(project["details"])
        card_html = strip_lines(f"""
            <details class="project-card">
            <summary>{project['title']}</summary>
            <div class="project-details">
            <p>{project['description']}</p>
            {details_html}
            <div class="tags">{tags_html}</div>
            <a href="{project['link']}" class="social-btn" target="_blank">View on GitHub</a>
            </div>
            </details>
        """)
        st.markdown(card_html, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

with certs_tab:
    st.markdown('<h2 class="section-title">My <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Certificates</span></h2>', unsafe_allow_html=True)

    # (title, details, explanation) -
    certificates = [
        ("English certificate", "C2 level (proficient) · Score: 220· Cambridge · 2023", "Proficient English speaker with a score of 220. Certificate can be sent to employers or universities as proof of English proficiency."),
        ("AIProHealth Summer School 2025", "eit Health and Co-founded by the European Union · 2025", "Course on the innovation of AI in healthcare, covering topics such as AI applications in medical imaging, drug discovery, and personalized medicine. Certificate can be sent to employers or universities as proof of participation."),
        ("GNSS Academy Space Week","GNSS Academy · 2025","Week long course about the basics of GNSS and its applications. Certificate of participation in the GNSS Academy Space Week event can be sent to employers or universities as proof of completion."),
        ("Coursera Space Safety","Technical University of Munich · 2026","Course about the current challenges in space safety, space debris mitigation, and the creation of space-based services. Certificate of completion for the Space Safety course on Coursera can be sent to employers or universities as proof of completion."),
    ]

    for title, info, explanation in certificates:
        st.info(
            f"**{title}**\n\n"
            f"*{info}*\n\n"
            f"{explanation}"
        )
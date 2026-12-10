import streamlit as st
import datetime as date
import base64
import json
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
        margin-top: 1.5rem;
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

    [data-testid="stTabs"] [data-baseweb="tab-list"] {
        gap: 0.35rem;
        border-bottom: 1px solid var(--color-primary-45);
    }

    [data-testid="stTabs"] [data-baseweb="tab-highlight"] {
        background-color: transparent !important;
    }

    [data-testid="stTabs"] button[role="tab"] {
        background: transparent;
        color: var(--color-text);
        border: 1px solid var(--color-primary-70);
        border-radius: 999px;
        padding: 0.75rem 1rem;
        min-height: 2.4rem;
        line-height: 1.2;
        transition: background-color 0.2s ease, color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease;
    }

    [data-testid="stTabs"] button[role="tab"]:hover {
        background: var(--color-primary-12);
        box-shadow: 0 0 0 1px var(--color-primary-30);
        transform: translateY(-1px);
    }

    [data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
        background: var(--color-primary);
        color: var(--color-text);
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
        grid-template-columns: repeat(4, 1fr);
        gap: 1.2rem;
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
        text-shadow: 0 0 4px var(--color-primary-45), 0 0 1px var(--color-primary-60);
    }

    [data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] summary {
        text-shadow: 0 0 8px var(--color-primary-70), 0 0 2px var(--color-primary-90);
    }

       with a subtle matching glow */
    [data-testid="stMarkdownContainer"] span.accent-highlight {
        color: var(--color-primary) !important;
        text-shadow: 0 0 6px var(--color-primary-50);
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
        text-shadow: 0 0 6px var(--color-primary-55), 0 0 2px var(--color-primary-70);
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

about_tab, projects_tab = st.tabs(["About / Skills", "Projects"])

with about_tab:
    # About section
    st.markdown('<h2 class="section-title">Hi, I\'m <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Duna</span></h2>', unsafe_allow_html=True)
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
        st.info(
            "Additional information:\n\n"
            "🍪 **Location**: Barcelona, Spain\n\n"
            "🍰 **Education**: Bachelor's degree in AI & Data Science engineering at LaSalle Campus University Ramon Llull\n\n"
            "🧋 **Interest**: Sketching, Travelling, Graphic Design, Space"
        )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # Skills Section
    st.markdown('<h2 class="section-title">Professional <span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Skills</span></h2>', unsafe_allow_html=True)
    render_icon_grid([
        ("assets/c.svg", "C"),
        ("assets/java.svg", "Java"),
        ("assets/mysql-icon.svg", "MySQL"),
        ("assets/python.svg", "Python"),
    ])

    st.markdown('<h2 class="section-title"><span class="accent-highlight" style="font-weight:700; color: var(--color-primary);">Tools</span> I Use</h2>', unsafe_allow_html=True)
    render_icon_grid([
        ("assets/intellij-idea.svg", "IntelliJ IDEA"),
        ("assets/clion.svg", "CLion"),
        ("assets/datagrip.svg", "DataGrip"),
        ("assets/webstorm.svg", "WebStorm"),
        ("assets/pycharm.svg", "PyCharm"),
        ("assets/visual-studio-code.svg", "VS Code"),
    ])

with projects_tab:
    # Project Section
    st.markdown('<h2 class="section-title">Featured Projects</h2>', unsafe_allow_html=True)

    projects = [
        {
            "title": "Creation of OS system - The Cytadel",
            "description": "A decentralized distributed application where independent nodes communicate, route data, and manage diplomacy and trade through concurrent processes without relying on a central server.",
            "details": '''
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> C, POSIX Threads (pthreads), Sockets (TCP/IP), Binary I/O, IPC (Inter-Process Communication), Makefile, MD5 Verification.</p>

                <p>The Citadel System is a decentralized, multi-process distributed application designed to establish a network of communication, diplomacy, and trade between independent nodes (representing "Great Houses" or Realms). Operating without a centralized server, each independent node acts as a router capable of handling multihops, dynamically routing files and control data across a network topology based on localized configuration files.</p>

                <p>The primary architecture centers on a Maester (the main node process) and a pool of concurrent, decoupled Envoy assistant processes delegated to manage active network I/O operations without stalling system control.</p>

                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Key Implementation Phases:</span></p>
                <ul class="fancy-list">
                    <li>Node Control &amp; Interface: Engineered the Maester main process, incorporating custom binary file parsers for inventory management (stock.db) and a modular, non-blocking case-insensitive command terminal utilizing standard system I/O (read/write system calls only).</li>
                    <li>Dynamic Multi-hop Routing &amp; Networking: Implemented standard network sockets to construct the peer-to-peer network matrix. Built an algorithmic routing subsystem that validates frame checksums and routes communications across neighbor nodes via configured or default paths.</li>
                    <li>Robust Data &amp; File Transfer Protocol: Built a fragmented custom protocol to handle binary file transmission (for political alliance sigils and trade ledger transactions). Incorporated runtime integrity checking using md5sum process integration and precise byte padding.</li>
                    <li>Internal Process Concurrency: Scaled the system to delegate dynamic networking pipelines concurrently. Implemented process forking (fork) and robust synchronization metrics to coordinate live communication pipelines between the main node and its array of Envoy subprocesses.</li>
                </ul>

                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technical Highlights &amp; Engineering Challenges:</span></p>
                <ul class="fancy-list">
                    <li>Strict Low-Level Constraints: Developed entirely under strict system requirements prohibiting high-level library functions (such as printf, scanf, or standard wrapper libraries). All user terminal logs and file transfers were executed strictly via low-level read() and write() system calls to emphasize structural core system comprehension.</li>
                    <li>Concurrency &amp; Coordination: Designed complex, multi-threaded inter-process synchronization structures to decouple asynchronous network wait-times from the responsive user shell interface.</li>
                    <li>Fault Tolerance &amp; Reliability: Handled graceful structural exits, memory deallocation, and interrupt signals (CTRL+C). Managed communication edge cases including timeout drops, corrupt frame checksum validation, and node disconnect crash mitigations.</li>
                </ul>
            ''',
            "tags": ["C", "POSIX Threads", "IPC"],
            "link": "https://github.com/Dmeymen/TheCytadel"
        },
        {
            "title": "Object-Oriented Programming - Nude Eye Project",
            "description": "A console-based marketplace to purchase items, designed for object-oriented programming principles, data persistence, and layered architecture, with future extensibility in mind.",
            "details": '''
                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> Java, JSON, CSV, UML diagrams, Class diagrams, JavaDoc, File I/O, GRASP principles, layered architecture.</p>

                <p>The Nude Eye Project is a console-based marketplace for buying and selling eyewear, developed in Java as a Minimum Viable Product (MVP) for Phases 1 and 2. It allows users to register, log in, search products by name or supplier, view their profile with purchase history, and manage a shopping cart with checkout. Data persistence is handled via JSON files (products, suppliers, clients) and CSV files (sales history), with all information read from and written to disk on demand.</p>

                <p>Designed with object-oriented principles, the system follows a layered architecture (presentation, business logic, persistence) and applies key GRASP patterns, such as Information Expert, Controller, and Polymorphism, to ensure low coupling and high cohesion. This design also anticipates future extensions, like varying VAT calculations and new customer types, as outlined for Phases 3 and 4. The project is documented with UML class diagrams and JavaDoc, following a phased delivery schedule.</p>

                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Key Implementation Phases:</span></p>
                <ul class="fancy-list">
                    <li>(Design) Create a UML class diagram defining the core domain classes (Product, Supplier, Client, Sale, Cart) and their relationships, applying encapsulation and abstraction.</li>
                    <li>(Implementation) Write the Java code based on the Phase 1 diagram. Implement console menus, JSON/CSV file I/O, and all MVP functionalities (registration, login, product search, profile, cart, checkout). Include JavaDoc documentation.</li>
                    <li>(Design) Extend the class diagram to support new requirements: different product types, customer tiers (B2B, online), and flexible pricing/VAT rules. Apply inheritance and polymorphism to handle variations cleanly.</li>
                    <li>(Implementation) Implement the extended design in Java, integrating the new features into the existing codebase.</li>
                </ul>

                <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technical Highlights &amp; Engineering Challenges:</span></p>
                <ul class="fancy-list">
                    <li>Object-oriented design: Full application of encapsulation, abstraction, inheritance, and polymorphism. Classes are designed with single responsibilities and clear boundaries between layers, following a layered architecture that separates Presentation (console menus), Business Logic (services), and Persistence (repositories) — ensuring low coupling and high cohesion.</li>
                    <li>Data persistence: Dual-format storage — JSON for structured entities (products, suppliers, clients) and CSV for flat sales history. All data is read/written on demand, with no unnecessary in-memory caching. File validation uses startup checks that ensure critical files (products.json, providers.json) exist and are well-formed, with graceful degradation when optional files (clients.json, sales.csv) are missing — they are created on first use.</li>
                    <li>Scalability for Phases 3 &amp; 4: New product types, customer roles, and pricing rules can be added without rewriting existing code, following the Open/Closed Principle — classes are open for extension (new subclasses) but closed for modification (existing code remains untouched), using interfaces and abstract classes liberally.</li>
                </ul>
            ''',
            "tags": ["Java", "JSON", "UML", "Layered Architecture"],
            "link": "https://github.com/Dmeymen/Nude_Eye_Project"
        },
        {
            "title": "Retrieval-Augmented Generation - LSDatasheet Chat",
            "description": "A local, multilingual PDF question-answering application that retrieves relevant passages from technical documents and generates answers with page-specific source references.",
            "details": '''
               <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> Python, Streamlit, Ollama, ChromaDB, PyPDF, PyMuPDF, Tesseract OCR, bge-m3 embeddings, BM25, Sentence Transformers.</p>

               <p>LSDatasheet Chat is a locally run application for asking questions about uploaded PDF datasheets and technical documents. It extracts and cleans page text, uses OCR when scanned pages do not contain enough selectable text, and splits the content into overlapping, sentence-aware chunks. ChromaDB stores the searchable vector index, while Ollama runs the embedding and language models locally.</p>

               <p>Users can chat about indexed documents in English, Spanish, or Catalan, review PDF and page references alongside answers, and request a document summary in their selected language. The interface supports multiple conversation sessions, configurable answer styles and generation parameters, plus optional hybrid retrieval and cross-encoder re-ranking.</p>

               <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Key Implementation Phases:</span></p>
               <ul class="fancy-list">
                   <li>PDF processing: Extract and clean text from document pages, use OCR as a fallback for scanned pages, and create overlapping chunks that respect sentence boundaries.</li>
                   <li>Indexing and retrieval: Generate embeddings with the local bge-m3 model, persist document vectors in ChromaDB, and optionally combine semantic search with BM25 or re-rank candidate passages.</li>
                   <li>Chat and evaluation: Generate locally hosted model responses grounded in retrieved passages, present document and page citations, and provide benchmark data and reports for evaluating retrieval and answer quality.</li>
               </ul>

               <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technical Highlights &amp; Engineering Challenges:</span></p>
               <ul class="fancy-list">
                    <li>Handling different PDF formats: Combines selectable-text extraction with OCR fallback for scanned pages, then prepares cleaned, page-aware chunks for indexing.</li>
                    <li>Grounded answers and traceability: Retrieves relevant document passages for generation and includes the source PDF name and page number so users can verify answers against the original material.</li>
                    <li>Flexible local retrieval: Keeps document embeddings and language generation on local tools, with optional BM25 hybrid search and cross-encoder re-ranking to compare retrieval configurations.</li>
               </ul>
            ''',
            "tags": ["Python", "Streamlit", "RAG", "Ollama", "ChromaDB"],
            "link": "https://github.com/Dmeymen/datasheet-rag-chat"
        },
        {
            "title": "Machine Learning - UraniaEr@vna - Galaxy Morphology Classification System",
            "description": "Development of a machine learning system for classifying galaxy morphologies.",
            "details": '''
               <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technologies:</span> Autoencoder, Convolutional Neural Networks (CNNs), K-Means Clustering, Gradient Boosting Classifier, FITS Files, StandardScaler, Streamlit, TensorFlow, scikit-learn, Astropy, Early Stopping, Multi-Input Neural Networks, Redshift Prediction.</p>

               <p>This project implements an automated galaxy classification pipeline that processes astronomical FITS images and metadata to predict both morphological type and redshift. The system employs an unsupervised convolutional autoencoder to compress 64x64 galaxy images into 128-dimensional visual fingerprints, which are then combined with CAS morphological parameters, Sérsic index, and bulge-to-total ratio to create a 133-dimensional feature vector.</p>

               <p>K-Means clustering generates pseudo-labels for six galaxy types (Elliptical, Spiral, Barred Spiral, Lenticular, Edge-On, Irregular), which a Gradient Boosting Classifier learns to reproduce with 0.95 accuracy. A separate multi-input CNN simultaneously predicts redshift values using both image data and Sérsic index. The complete pipeline is deployed as an interactive Streamlit web application allowing users to upload FITS files, visualize galaxies with adjustable colormaps and stretches, and download professional-formatted PDF reports.</p>

               <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Key Implementation Phases:</span></p>
               <ul class="fancy-list">
                   <li>Data acquisition and preprocessing: Downloaded the COSMOS dataset with 100,000 FITS files and implemented a loader to read images, apply background subtraction and log scaling, resize to 64x64, and extract CAS parameters, Sérsic index, and BTT values from catalog metadata.</li>
                   <li>Model development and training: Built an autoencoder for 128-dimensional feature extraction, ran K-Means clustering on combined feature vectors, applied rule-based label mapping using BTT and Sérsic thresholds, trained a Gradient Boosting Classifier achieving 0.95 accuracy, and developed a multi-input CNN for redshift prediction.</li>
                   <li>Evaluation and analysis: Assessed classifier performance through confusion matrices and confidence histograms, evaluated redshift CNN with MAE of 1.459 and negative R² of -0.645, visualized feature space separation via PCA, and verified cluster averages matched known astronomical properties.</li>
                   <li>Application deployment and integration: Built a Streamlit web interface with four interactive tabs, implemented backend model loading and real-time visualization with adjustable colormaps, generated downloadable PDF reports with professional branding, and added error handling for robust user experience.</li>
               </ul>

               <p><span class="accent-highlight" style='font-weight:700; color: var(--color-primary);'>Core Technical Highlights &amp; Engineering Challenges:</span></p>
               <ul class="fancy-list">
                    <li>Unsupervised classification without ground truth labels: The COSMOS dataset lacks morphological labels, requiring an innovative pipeline combining autoencoder feature extraction, K-Means clustering for pseudo-labels, and heuristic rule-based mapping using BTT and Sérsic index, achieving 0.95 classifier accuracy despite no manually labeled data, though this reflects agreement with K-Means rather than true astronomical truth.</li>
                    <li>Multi-modal feature integration for galaxy characterization: Heterogeneous data types including visual pixels, CAS parameters, Sérsic index, and BTT were combined into a 133-dimensional vector using StandardScaler to harmonize different numerical ranges, with PCA visualization confirming clear separation between morphological types in feature space.</li>
                    <li>Computational constraints and training optimization: Processing thousands of FITS files on Google Colab required binary serialization to save preprocessed data and avoid repeated I/O operations, while a simplified 1,000-sample backend enabled rapid debugging, yet the redshift CNN still performed poorly due to the difficulty of photometric redshift estimation from low-resolution single-band images.</li>
               </ul>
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
